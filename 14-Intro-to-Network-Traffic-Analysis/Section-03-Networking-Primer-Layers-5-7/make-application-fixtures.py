#!/usr/bin/env python3
"""Original offline HTTP/FTP and optional TLS fixture; no network sockets."""
import argparse
import ipaddress
import json
import ssl
import struct
import subprocess
import tempfile
from pathlib import Path

C, S = "192.0.2.10", "192.0.2.20"
MACS = {C: bytes.fromhex("020000000010"), S: bytes.fromhex("020000000020")}
REQUEST = b"GET /health HTTP/1.1\r\nHost: demo.example\r\n\r\n"
REPLY = b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 2\r\n\r\nOK"

def check(data):
    if len(data) % 2:
        data += b"\0"
    n = sum(struct.unpack("!" + "H" * (len(data)//2), data))
    while n >> 16:
        n = (n & 65535) + (n >> 16)
    return (~n) & 65535

def ip(addr):
    return ipaddress.IPv4Address(addr).packed

def packet(src, dst, sport, dport, seq, ack, flags, ident, payload):
    tcp=struct.pack("!HHIIBBHHH",sport,dport,seq,ack,0x50,flags,32768,0,0)+payload
    pseudo=ip(src)+ip(dst)+struct.pack("!BBH",0,6,len(tcp))
    tcp=tcp[:16]+struct.pack("!H",check(pseudo+tcp))+tcp[18:]
    hdr=struct.pack("!BBHHHBBH4s4s",0x45,0,20+len(tcp),ident,0x4000,64,6,0,ip(src),ip(dst))
    hdr=hdr[:10]+struct.pack("!H",check(hdr))+hdr[12:]
    return (MACS[dst]+MACS[src]+b"\x08\x00"+hdr+tcp).ljust(60,b"\0")

class Flow:
    """Synthetic bidirectional TCP wrapper: handshake, payload/ACK, graceful teardown."""
    def __init__(self, rows, cport, sport):
        self.rows=rows
        self.ports=(cport,sport)
        self.seq=[10000+cport,20000+sport]
        self.emit(0,2)
        self.emit(1,18)
        self.emit(0,16)

    def emit(self, side, flags, data=b""):
        other=1-side
        endpoints=(C,S)
        ack=self.seq[other] if flags&16 else 0
        self.rows.append(packet(endpoints[side],endpoints[other],self.ports[side],
            self.ports[other],self.seq[side],ack,flags,len(self.rows)+1,data))
        self.seq[side]+=len(data)+bool(flags&2)+bool(flags&1)

    def send(self, side, data):
        # Split longer records into bounded TCP payloads.
        for i in range(0,len(data),1200):
            self.emit(side,24,data[i:i+1200])
            self.emit(1-side,16)

    def close(self):
        self.emit(0,17)
        self.emit(1,16)
        self.emit(1,17)
        self.emit(0,16)

def clear_rows():
    rows=[]
    h=Flow(rows,51000,80)
    h.send(0,REQUEST);h.send(1,REPLY);h.close()
    f=Flow(rows,52000,21)
    dialogue=[
        (1,b"220 Synthetic FTP ready\r\n"),
        (0,b"USER fixture-demo\r\n"),(1,b"331 Password requested\r\n"),
        (0,b"PASS fixture-not-a-secret\r\n"),(1,b"230 Logged in\r\n"),
        (0,b"PWD\r\n"),(1,b'257 "/demo"\r\n'),
        (0,b"CWD /demo\r\n"),(1,b"250 Directory changed\r\n"),
        (0,b"TYPE I\r\n"),(1,b"200 Type set\r\n"),
        (0,b"SIZE public.txt\r\n"),(1,b"213 7\r\n"),
        (0,b"PASV\r\n"),(1,b"227 Entering Passive Mode (192,0,2,20,195,80)\r\n"),
    ]
    for side,data in dialogue: f.send(side,data)
    d=Flow(rows,52001,50000)
    f.send(0,b"RETR public.txt\r\n");f.send(1,b"150 Opening data connection\r\n")
    d.send(1,b"sample\n");d.close()
    f.send(1,b"226 Transfer complete\r\n")
    f.send(0,b"QUIT\r\n");f.send(1,b"221 Goodbye\r\n");f.close()
    return rows

def tls_rows():
    # OpenSSL creates a disposable certificate; only this local client trusts it.
    with tempfile.TemporaryDirectory(prefix="offline-tls-") as temp:
        cert,key=Path(temp)/"cert.pem",Path(temp)/"key.pem"
        subprocess.run(["openssl","req","-x509","-newkey","rsa:2048","-nodes",
            "-keyout",str(key),"-out",str(cert),"-days","1","-subj","/CN=demo.example",
            "-addext","subjectAltName=DNS:demo.example"],check=True,capture_output=True)
        sc=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        sc.minimum_version=sc.maximum_version=ssl.TLSVersion.TLSv1_3
        sc.load_cert_chain(cert,key)
        sc.num_tickets=0
        cc=ssl.create_default_context(cafile=str(cert))
        cc.minimum_version=cc.maximum_version=ssl.TLSVersion.TLSv1_3
        c_in,c_out,s_in,s_out=(ssl.MemoryBIO() for _ in range(4))
        c=cc.wrap_bio(c_in,c_out,server_hostname="demo.example")
        s=sc.wrap_bio(s_in,s_out,server_side=True)
        rows=[];flow=Flow(rows,53000,443)
        def pump():
            for side,source,dest in ((0,c_out,s_in),(1,s_out,c_in)):
                while source.pending:
                    data=source.read()
                    flow.send(side,data)
                    dest.write(data)
        done=[False,False]
        for _ in range(50):
            for i,peer in enumerate((c,s)):
                if not done[i]:
                    try:
                        peer.do_handshake();done[i]=True
                    except ssl.SSLWantReadError:
                        pass
                    pump()
            if all(done): break
        if not all(done):
            raise RuntimeError("in-memory handshake incomplete")
        assert c.version()==s.version()=="TLSv1.3"
        assert c.write(REQUEST)==len(REQUEST);pump()
        got=s.read(8192)
        assert got==REQUEST
        assert s.write(REPLY)==len(REPLY);pump()
        assert c.read(8192)==REPLY
        # Exchange close_notify via in-memory TLS shutdown.
        closed=[False,False]
        for _ in range(50):
            for i,peer in enumerate((c,s)):
                if not closed[i]:
                    try:
                        peer.unwrap();closed[i]=True
                    except ssl.SSLWantReadError:
                        pass
                    pump()
            if all(closed): break
        if not all(closed): raise RuntimeError("TLS close_notify incomplete")
        flow.close()
        print("Verified TLS 1.3, hostname/certificate validation, HTTP request/response and shutdown in memory.")
        return rows

def write_pcap(path,rows):
    with path.open("xb") as out:
        out.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
        for i,fr in enumerate(rows):
            out.write(struct.pack("<IIII",1767225600+i//10,(i%10)*100000,len(fr),len(fr)))
            out.write(fr)
    print(f"Wrote {path.name}: {len(rows)} frames, {path.stat().st_size} bytes")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory",type=Path)
    p.add_argument("--tls",action="store_true",help="also run in-memory TLS 1.3; openssl CLI needed")
    a=p.parse_args()
    # Build all data before opening destination; do not overwrite existing paths.
    if a.directory.exists(): p.error("output directory already exists")
    rows=clear_rows()
    tr=tls_rows() if a.tls else None
    a.directory.mkdir()
    write_pcap(a.directory/"web-ftp.pcap",rows)
    if tr is not None: write_pcap(a.directory/"tls-demo.pcap",tr)
    events=[
        {"source":"192.0.2.30","target":"192.0.2.20","minute":1,"result":"failure","context":"fictional workstation"},
        {"source":"192.0.2.30","target":"192.0.2.20","minute":2,"result":"success","context":"fictional workstation"},
    ]+[
        {"source":"192.0.2.40","target":"192.0.2.20","minute":m,"result":"failure","context":"fictional service; reason unknown"}
        for m in (3,4,5,6)
    ]
    with (a.directory/"smb-events.jsonl").open("x",encoding="utf-8") as out:
        for event in events: out.write(json.dumps(event,sort_keys=True)+"\n")

if __name__=="__main__":
    main()
