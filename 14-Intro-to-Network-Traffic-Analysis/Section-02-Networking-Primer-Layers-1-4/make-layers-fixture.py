#!/usr/bin/env python3
"""Write an artificial Ethernet classic PCAP. No sockets, traffic or real capture."""
import argparse
import ipaddress
import struct
from pathlib import Path

C, S = "192.0.2.10", "192.0.2.20"
R = "198.51.100.20"
C6, D6 = "2001:db8::10", "2001:db8::53"
CM, SM, G1, G2, RM, DM = map(bytes.fromhex, (
    "020000000010", "020000000020", "020000000001",
    "020000000101", "020000000120", "020000000053"))

def ip(addr):
    return ipaddress.ip_address(addr).packed

def check(data):
    if len(data) % 2:
        data += b"\0"
    value = sum(struct.unpack("!" + "H" * (len(data)//2), data))
    while value >> 16:
        value = (value & 65535) + (value >> 16)
    return (~value) & 65535

def pseudo(src, dst, proto, segment):
    addresses = ip(src) + ip(dst)
    suffix = (struct.pack("!I3xB", len(segment), proto) if ":" in src
              else struct.pack("!BBH", 0, proto, len(segment)))
    return addresses + suffix + segment

def frame4(src,dst,sm,dm,proto,segment,ident,ttl=64):
    header = struct.pack("!BBHHHBBH4s4s",0x45,0,20+len(segment),
                         ident,0x4000,ttl,proto,0,ip(src),ip(dst))
    header = header[:10] + struct.pack("!H",check(header)) + header[12:]
    return (dm+sm+b"\x08\x00"+header+segment).ljust(60,b"\0")

def frame6(src,dst,sm,dm,proto,segment,hop=64):
    header=struct.pack("!IHBB16s16s",6<<28,len(segment),proto,hop,ip(src),ip(dst))
    return (dm+sm+b"\x86\xdd"+header+segment).ljust(60,b"\0")

def tcp(src,dst,sm,dm,sport,dport,seq,ack,flags,ident,data=b"",options=b""):
    assert len(options)%4==0
    header=struct.pack("!HHIIBBHHH",sport,dport,seq,ack,
        ((20+len(options))//4)<<4,flags,32768,0,0)+options
    segment=header+data
    segment=segment[:16]+struct.pack("!H",check(pseudo(src,dst,6,segment)))+segment[18:]
    return frame4(src,dst,sm,dm,6,segment,ident)

def udp(src,dst,sport,dport,data):
    segment=struct.pack("!HHHH",sport,dport,8+len(data),0)+data
    return segment[:6]+struct.pack("!H",check(pseudo(src,dst,17,segment)) or 65535)+segment[8:]

def records():
    req=b"GET /health HTTP/1.1\r\nHost: demo.example\r\n\r\n"
    reply=b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nOK"
    cn=1201+len(req)
    sn=5001+len(reply)
    # TCP options: MSS 1460, SACK permitted, window scale 7, NOP padding.
    opts=b"\x02\x04\x05\xb4\x04\x02\x03\x03\x07\x01\x01\x01"
    def from_c(seq,ack,flags,num,data=b"",options=b""):
        return tcp(C,S,CM,SM,51000,80,seq,ack,flags,num,data,options)
    def from_s(seq,ack,flags,num,data=b"",options=b""):
        return tcp(S,C,SM,CM,80,51000,seq,ack,flags,num,data,options)
    rows=[
        from_c(1200,0,0x02,1,options=opts),
        from_s(5000,1201,0x12,2,options=opts),
        from_c(1201,5001,0x10,3),
        from_c(1201,5001,0x18,4,req),
        from_s(5001,cn,0x10,5),
        from_s(5001,cn,0x18,6,reply),
        from_c(cn,sn,0x10,7),
        from_c(cn,sn,0x11,8),
        from_s(sn,cn+1,0x10,9),
        from_s(sn,cn+1,0x11,10),
        from_c(cn+1,sn+1,0x10,11),
    ]
    segment=udp(C,R,52000,9000,b"synthetic hop example")
    rows += [frame4(C,R,CM,G1,17,segment,12,64),
             frame4(C,R,G2,RM,17,segment,12,63)]
    question=b"\x04demo\x07example\x00"+struct.pack("!HH",1,1)
    query=struct.pack("!HHHHHH",0x5678,0x0100,1,0,0,0)+question
    answer=(struct.pack("!HHHHHH",0x5678,0x8180,1,1,0,0)+question+
            b"\xc0\x0c"+struct.pack("!HHIH",1,1,60,4)+ip(S))
    rows += [frame6(C6,D6,CM,DM,17,udp(C6,D6,53000,53,query)),
             frame6(D6,C6,DM,CM,17,udp(D6,C6,53,53000,answer))]
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path); a=p.parse_args()
    frames=records()
    with a.output.open("xb") as out:
        out.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
        for n,record in enumerate(frames):
            out.write(struct.pack("<IIII",1767225600+n//10,(n%10)*100000,len(record),len(record)))
            out.write(record)
    print(f"Wrote {len(frames)} synthetic frames ({a.output.stat().st_size} bytes).")

if __name__=="__main__":
    main()
