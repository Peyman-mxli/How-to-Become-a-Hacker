#!/usr/bin/env python3
"""Private offline TLS compatibility comparison, not an RDP session.
Uses only locally generated ephemeral keys and synthetic HTTP. No sockets.
Legacy static RSA is limited to this isolated in-memory demonstration.
Never commit the generated output directory, which contains private keys/logs.
"""
import argparse
import hashlib
import ipaddress
import json
import os
import shutil
import ssl
import struct
import subprocess
from pathlib import Path

C, S = "192.0.2.10", "192.0.2.20"
MACS = {C: bytes.fromhex("020000000010"), S: bytes.fromhex("020000000020")}
REQUEST = b"GET /offline-training HTTP/1.1\r\nHost: demo.example\r\nConnection: close\r\n\r\n"
REPLY = b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nOK"
MODES = (
    ("tls12-static-rsa", ssl.TLSVersion.TLSv1_2, "AES128-GCM-SHA256"),
    ("tls12-ecdhe-rsa", ssl.TLSVersion.TLSv1_2, "ECDHE-RSA-AES128-GCM-SHA256"),
    ("tls13", ssl.TLSVersion.TLSv1_3, None),
)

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


def session(mode, version, cipher, cert, key, keylog):
    sc=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    cc=ssl.create_default_context(cafile=str(cert))
    for context in (sc,cc):
        context.minimum_version=context.maximum_version=version
        context.options |= ssl.OP_NO_TICKET
        if cipher:
            context.set_ciphers(cipher)
    sc.num_tickets=0
    sc.load_cert_chain(cert,key)
    cc.keylog_filename=str(keylog)
    ci,co,si,so=(ssl.MemoryBIO() for _ in range(4))
    client=cc.wrap_bio(ci,co,server_hostname="demo.example")
    server=sc.wrap_bio(si,so,server_side=True)
    rows=[];flow=Flow(rows,56000,443)
    def pump():
        for side,source,dest in ((0,co,si),(1,so,ci)):
            while source.pending:
                record=source.read()
                flow.send(side,record)
                dest.write(record)
    def exchange(operation):
        done=[False,False]
        for _ in range(100):
            for i,peer in enumerate((client,server)):
                if not done[i]:
                    try:
                        operation(peer);done[i]=True
                    except ssl.SSLWantReadError:
                        pass
                    pump()
            if all(done):
                return
        raise RuntimeError("in-memory TLS operation did not finish")
    exchange(lambda peer: peer.do_handshake())
    assert client.version()==server.version()
    assert client.cipher()==server.cipher()
    verdict={"mode":mode,"status":"NEGOTIATED","version":client.version(),"cipher":client.cipher()[0],
             "session_reused":client.session_reused,"hostname_verified":cc.check_hostname and cc.verify_mode==ssl.CERT_REQUIRED}
    assert not client.session_reused
    assert verdict["hostname_verified"]
    assert client.write(REQUEST)==len(REQUEST);pump()
    assert server.read(8192)==REQUEST
    assert server.write(REPLY)==len(REPLY);pump()
    assert client.read(8192)==REPLY
    exchange(lambda peer: peer.unwrap())
    flow.close()
    verdict["frames"]=len(rows)
    verdict["application_exchange_verified"]=True
    return rows,verdict

def write_pcap(path,rows):
    with path.open("xb") as out:
        out.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
        for i,frame in enumerate(rows):
            out.write(struct.pack("<IIII",1767225600+i//10,(i%10)*100000,len(frame),len(frame)))
            out.write(frame)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory",type=Path,help="new PRIVATE directory, outside any Git working tree")
    a=p.parse_args()
    if a.directory.exists():
        p.error("output directory already exists")
    if not shutil.which("openssl"):
        p.error("OpenSSL CLI required")
    # Restrict files created by this process on POSIX; Windows ACLs require user verification.
    os.umask(0o077)
    a.directory.mkdir(mode=0o700)
    private=a.directory/"private";private.mkdir(mode=0o700)
    cert,key=private/"server.crt",private/"server.key"
    subprocess.run(["openssl","req","-x509","-newkey","rsa:2048","-nodes","-keyout",str(key),
        "-out",str(cert),"-days","1","-subj","/CN=demo.example","-addext","subjectAltName=DNS:demo.example"],
        check=True,capture_output=True)
    key.chmod(0o600)
    summary=[]
    for mode,version,cipher in MODES:
        log=private/(mode+".keys")
        try:
            rows,verdict=session(mode,version,cipher,cert,key,log)
        except ssl.SSLError as error:
            summary.append({"mode":mode,"status":"UNSUPPORTED_OR_FAILED","reason":error.reason or "TLS error"})
            continue
        path=a.directory/(mode+".pcap")
        write_pcap(path,rows)
        log.chmod(0o600)
        verdict["pcap_sha256"]=hashlib.sha256(path.read_bytes()).hexdigest()
        summary.append(verdict)
    with (a.directory/"summary.json").open("x",encoding="utf-8") as out:
        json.dump(summary,out,indent=2);out.write("\n")
    for item in summary:
        print(item["mode"],item["status"],item.get("version",""),item.get("cipher",""),item.get("frames",""))
    print("Private test artifacts generated. Never commit keys, keylogs or captures with secrets.")

if __name__=="__main__":
    main()
