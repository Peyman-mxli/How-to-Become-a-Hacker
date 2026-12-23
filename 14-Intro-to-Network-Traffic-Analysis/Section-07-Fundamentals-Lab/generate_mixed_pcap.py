"""Create a deterministic nine-frame Ethernet/IPv4 training PCAP, no network I/O."""
import argparse
import struct
from ipaddress import IPv4Address
from pathlib import Path

A = IPv4Address("192.0.2.10").packed
B = IPv4Address("198.51.100.20").packed
AM = bytes.fromhex("02000000000a")
BM = bytes.fromhex("020000000014")

def checksum(data):
    if len(data) % 2:
        data += b"\0"
    value = sum(struct.unpack("!%dH" % (len(data)//2), data))
    while value >> 16:
        value = (value & 65535) + (value >> 16)
    return (~value) & 65535

def endpoints(reverse):
    return (B, A, BM, AM) if reverse else (A, B, AM, BM)

def wrap(reverse, proto, payload, ident):
    src, dst, sm, dm = endpoints(reverse)
    iph = struct.pack("!BBHHHBBH4s4s", 0x45,0,20+len(payload),ident,0x4000,64,proto,0,src,dst)
    iph = iph[:10]+struct.pack("!H",checksum(iph))+iph[12:]
    return dm+sm+b"\x08\x00"+iph+payload

def pseudo(reverse, proto, length):
    src,dst,_,_ = endpoints(reverse)
    return src+dst+struct.pack("!BBH",0,proto,length)

def tcp(reverse,seq,ack,flags,payload,ident):
    sport,dport = (8080,53000) if reverse else (53000,8080)
    h = struct.pack("!HHIIHHHH",sport,dport,seq,ack,(5<<12)|flags,4096,0,0)
    c = checksum(pseudo(reverse,6,len(h)+len(payload))+h+payload)
    return wrap(reverse,6,h[:16]+struct.pack("!H",c)+h[18:]+payload,ident)

def icmp(reverse,ident):
    h = struct.pack("!BBHHH",0 if reverse else 8,0,0,42,1)+b"TEST"
    return wrap(reverse,1,h[:2]+struct.pack("!H",checksum(h))+h[4:],ident)

def udp(reverse,payload,ident):
    sport,dport = (9000,54000) if reverse else (54000,9000)
    h = struct.pack("!HHHH",sport,dport,8+len(payload),0)
    c = checksum(pseudo(reverse,17,8+len(payload))+h+payload) or 65535
    return wrap(reverse,17,h[:6]+struct.pack("!H",c)+payload,ident)

def frames():
    yield tcp(False,100000,0,2,b"",1)
    yield tcp(True,900000,100001,18,b"",2)
    yield tcp(False,100001,900001,16,b"",3)
    yield tcp(False,100001,900001,24,b"HELLO",4)
    yield tcp(True,900001,100006,16,b"",5)
    yield icmp(False,6)
    yield icmp(True,7)
    yield udp(False,b"PING",8)
    yield udp(True,b"PONG",9)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    try:
        with args.output.open("xb") as f:
            f.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
            for i,frame in enumerate(frames(),1):
                f.write(struct.pack("<IIII",1700000000,i*1000,len(frame),len(frame)))
                f.write(frame)
    except FileExistsError:
        parser.error("refusing to overwrite existing file")
    print("9 fictional frames written (5 TCP, 2 ICMP, 2 UDP)")
if __name__=="__main__":
    main()
