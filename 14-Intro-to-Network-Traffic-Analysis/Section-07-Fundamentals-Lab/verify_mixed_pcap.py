"""Verify only the companion fictional classic-PCAP fixture, no network I/O."""
import argparse
import struct
from collections import Counter
from pathlib import Path

def valid_checksum(data):
    if len(data) % 2:
        data += b"\0"
    total=sum(int.from_bytes(data[i:i+2],"big") for i in range(0,len(data),2))
    while total >> 16:
        total=(total & 65535)+(total >> 16)
    return total==65535

def verify(path):
    data=path.read_bytes()
    if len(data)<24 or struct.unpack_from("<IHHIIII",data)!=(0xa1b2c3d4,2,4,0,0,65535,1):
        raise ValueError("not the expected classic Ethernet PCAP header")
    pos=24
    counts=Counter()
    tcp_states=[]
    icmp_types=[]
    udp_payloads=[]
    ports=[]
    while pos<len(data):
        if pos+16>len(data):
            raise ValueError("truncated record header")
        _,_,cap,original=struct.unpack_from("<IIII",data,pos)
        pos+=16
        frame=data[pos:pos+cap]
        pos+=cap
        if cap!=original or len(frame)!=cap or len(frame)<34 or frame[12:14]!=b"\x08\x00":
            raise ValueError("invalid expected complete IPv4 frame")
        ip=frame[14:34]
        segment=frame[34:]
        proto=ip[9]
        if ip[0]!=0x45 or int.from_bytes(ip[2:4],"big")!=len(frame)-14 or not valid_checksum(ip):
            raise ValueError("bad IPv4 header")
        counts[proto]+=1
        pseudo=ip[12:20]+struct.pack("!BBH",0,proto,len(segment))
        if proto==6:
            if len(segment)<20 or not valid_checksum(pseudo+segment):
                raise ValueError("bad TCP segment")
            sp,dp,seq,ack,flags=struct.unpack_from("!HHIIH",segment)
            if flags>>12!=5:
                raise ValueError("unexpected TCP header length")
            tcp_states.append((seq,ack,flags&255,segment[20:]))
            ports.append((sp,dp))
        elif proto==1:
            if len(segment)<8 or not valid_checksum(segment) or segment[8:]!=b"TEST":
                raise ValueError("bad ICMP message")
            icmp_types.append(segment[0])
        elif proto==17:
            if len(segment)<8 or not valid_checksum(pseudo+segment):
                raise ValueError("bad UDP datagram")
            sp,dp,sz,_=struct.unpack_from("!HHHH",segment)
            if sz!=len(segment) or (sp,dp) not in [(54000,9000),(9000,54000)]:
                raise ValueError("unexpected UDP header")
            udp_payloads.append(segment[8:])
    expected=[(100000,0,2,b""),(900000,100001,18,b""),(100001,900001,16,b""),(100001,900001,24,b"HELLO"),(900001,100006,16,b"")]
    if counts!=Counter({6:5,1:2,17:2}) or tcp_states!=expected or icmp_types!=[8,0] or udp_payloads!=[b"PING",b"PONG"]:
        raise ValueError("fixture content mismatch")
    either=sum(8080 in pair for pair in ports)
    src=sum(pair[0]==8080 for pair in ports)
    dst=sum(pair[1]==8080 for pair in ports)
    if (either,src,dst)!=(5,2,3):
        raise ValueError("unexpected port counts")
    return len(data),either,src,dst

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    args=p.parse_args()
    try:
        size,either,src,dst=verify(args.input)
    except (ValueError,OSError,struct.error) as exc:
        p.error(str(exc))
    print(f"PASS: {size} bytes; 9 frames (5 TCP, 2 ICMP, 2 UDP); validated checksums and fields")
    print(f"TCP 8080 matching counts: either={either}; source={src}; destination={dst}")
if __name__=="__main__":
    main()
