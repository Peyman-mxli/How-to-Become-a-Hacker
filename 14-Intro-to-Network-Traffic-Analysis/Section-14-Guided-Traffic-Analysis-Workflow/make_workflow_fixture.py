#!/usr/bin/env python3
"""Offline, harmless original TCP workflow fixture and fictional audit context.
No sockets, actual RDP application data, shell, account changes, or credentials.
Reuses the portfolio's original Section 3 synthetic packet construction.
"""
import argparse
import csv
import hashlib
import ipaddress
import struct
from pathlib import Path

C, S, R = "192.0.2.10", "192.0.2.20", "192.0.2.30"
MACS = {C: bytes.fromhex("020000000010"), S: bytes.fromhex("020000000020"), R: bytes.fromhex("020000000030")}
EPOCH = 1767225600
AUDIT = (
    ("2026-01-01T00:00:01Z","maint-desktop","4624","10","training-support","ticket-A100","approved maintenance record; no shared connection identifier"),
    ("2026-01-01T00:00:02Z","other-training-host","4720","","training-service","ticket-B200","account creation in separate fictional maintenance context"),
    ("2026-01-01T00:00:03Z","other-training-host","4732","","training-service","ticket-B200","fictional group membership event; actual group unspecified"),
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
    def __init__(self, rows, cport, sport, endpoints):
        self.rows=rows
        self.endpoints=endpoints
        self.ports=(cport,sport)
        self.seq=[10000+cport,20000+sport]
        self.emit(0,2)
        self.emit(1,18)
        self.emit(0,16)

    def emit(self, side, flags, data=b""):
        other=1-side
        endpoints=self.endpoints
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


def make_rows():
    rows = []
    h=Flow(rows,55000,80,(C,S))
    h.send(0,b"GET /health HTTP/1.1\r\nHost: training.example\r\nConnection: close\r\n\r\n")
    h.send(1,b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 2\r\nConnection: close\r\n\r\nOK")
    h.close()
    s=Flow(rows,55001,49172,(C,S))
    s.send(0,b"TRAINING STATUS?\n")
    s.send(1,b"TRAINING STATUS: OK\n")
    s.close()
    r=Flow(rows,55002,3389,(C,R))
    r.close() # no application bytes, no RDP negotiation or logon
    return rows

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path,help="new output directory")
    args=parser.parse_args()
    if args.directory.exists():
        parser.error("output directory already exists")
    rows=make_rows()
    args.directory.mkdir()
    p=args.directory/"workflow-training.pcap"
    with p.open("xb") as out:
        out.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
        for i,frame in enumerate(rows):
            out.write(struct.pack("<IIII",EPOCH+i//10,(i%10)*100000,len(frame),len(frame)))
            out.write(frame)
    a=args.directory/"fictional-audit-context.csv"
    with a.open("x",encoding="utf-8",newline="") as out:
        writer=csv.writer(out,lineterminator="\n")
        writer.writerow(("utc","host_label","event_id","logon_type","subject_label","ticket_ref","fictional_context"))
        writer.writerows(AUDIT)
    print(f"{p.name}: {len(rows)} frames, {p.stat().st_size} bytes, SHA-256 {hashlib.sha256(p.read_bytes()).hexdigest()}")
    print(f"{a.name}: {len(AUDIT)} fictional records, SHA-256 {hashlib.sha256(a.read_bytes()).hexdigest()}")

if __name__=="__main__":
    main()
