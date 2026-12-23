"""Generate an original fictional Ethernet/IPv4 DNS and HTTP PCAP; no network I/O."""
import argparse
import struct
from ipaddress import IPv4Address, IPv6Address
from pathlib import Path

CLIENT, DNS, WEB = ("192.0.2.10", "192.0.2.53", "198.51.100.20")
MAC = {CLIENT: bytes.fromhex("02000000000a"),
       DNS: bytes.fromhex("020000000035"),
       WEB: bytes.fromhex("020000000014")}

def pack_ip(value):
    return IPv4Address(value).packed

def checksum(data):
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack("!%dH" % (len(data)//2), data))
    while total >> 16:
        total = (total & 65535) + (total >> 16)
    return (~total) & 65535

def ip_frame(src, dst, proto, segment, ident):
    header = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20+len(segment),
                         ident, 0x4000, 64, proto, 0, pack_ip(src), pack_ip(dst))
    header = header[:10] + struct.pack("!H", checksum(header)) + header[12:]
    return MAC[dst] + MAC[src] + b"\x08\x00" + header + segment

def pseudo(src, dst, proto, n):
    return pack_ip(src) + pack_ip(dst) + struct.pack("!BBH", 0, proto, n)

def udp(src, dst, sp, dp, payload, ident):
    header = struct.pack("!HHHH", sp, dp, 8+len(payload), 0)
    check = checksum(pseudo(src,dst,17,len(header)+len(payload))+header+payload) or 65535
    return ip_frame(src,dst,17,header[:6]+struct.pack("!H",check)+payload,ident)

def tcp(src, dst, sp, dp, seq, ack, fl, payload, ident):
    header = struct.pack("!HHIIHHHH", sp, dp, seq, ack, (5<<12)|fl, 4096,0,0)
    check = checksum(pseudo(src,dst,6,len(header)+len(payload))+header+payload)
    return ip_frame(src,dst,6,header[:16]+struct.pack("!H",check)+header[18:]+payload,ident)

def name(domain):
    return b"".join(bytes([len(x)])+x.encode("ascii") for x in domain.split(".")) + b"\0"

def dns_message(ident, domain, qtype, data=None):
    q = name(domain)+struct.pack("!HH",qtype,1)
    response = data is not None
    h = struct.pack("!HHHHHH",ident,0x8180 if response else 0x0100,1,int(response),0,0)
    rr = b"\xc0\x0c"+struct.pack("!HHIH",qtype,1,300,len(data))+data if response else b""
    return h+q+rr

def frames():
    pairs = [("portal.example",1,IPv4Address(WEB).packed),
             ("portal.example",28,IPv6Address("2001:db8::20").packed),
             ("alias.example",5,name("portal.example"))]
    i = 1
    for idx,(domain,typ,data) in enumerate(pairs):
        ident=0x3000+idx
        sp=55000+idx
        yield udp(CLIENT,DNS,sp,53,dns_message(ident,domain,typ),i); i+=1
        yield udp(DNS,CLIENT,53,sp,dns_message(ident,domain,typ,data),i); i+=1
    # An aborted attempt, not an established conversation.
    yield tcp(CLIENT,WEB,51000,80,100,0,2,b"",i); i+=1
    yield tcp(WEB,CLIENT,80,51000,500,101,18,b"",i); i+=1
    yield tcp(CLIENT,WEB,51000,80,101,0,4,b"",i); i+=1
    # Then a successful handshake and two HTTP/1.1 exchanges.
    sp=51001; cs=1000; ss=9000
    yield tcp(CLIENT,WEB,sp,80,cs,0,2,b"",i); i+=1; cs+=1
    yield tcp(WEB,CLIENT,80,sp,ss,cs,18,b"",i); i+=1; ss+=1
    yield tcp(CLIENT,WEB,sp,80,cs,ss,16,b"",i); i+=1
    exchanges=[
        (b"GET /health HTTP/1.1\r\nHost: portal.example\r\n\r\n",
         b"HTTP/1.1 200 OK\r\nServer: TrainingHTTP/1.0\r\nContent-Length: 2\r\n\r\nOK"),
        (b"POST /report HTTP/1.1\r\nHost: portal.example\r\nContent-Length: 4\r\n\r\nTEST",
         b"HTTP/1.1 201 Created\r\nServer: TrainingHTTP/1.0\r\nContent-Length: 0\r\n\r\n")]
    for req,res in exchanges:
        yield tcp(CLIENT,WEB,sp,80,cs,ss,24,req,i); i+=1; cs+=len(req)
        yield tcp(WEB,CLIENT,80,sp,ss,cs,24,res,i); i+=1; ss+=len(res)
    yield tcp(CLIENT,WEB,sp,80,cs,ss,16,b"",i)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    try:
        with a.output.open("xb") as out:
            out.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
            for i,frame in enumerate(frames(),1):
                out.write(struct.pack("<IIII",1700000000,i*1000,len(frame),len(frame)))
                out.write(frame)
    except FileExistsError:
        p.error("refusing to overwrite existing file")
    print("17 fictional frames written: 6 DNS, 11 TCP; no network traffic sent")

if __name__=="__main__":
    main()
