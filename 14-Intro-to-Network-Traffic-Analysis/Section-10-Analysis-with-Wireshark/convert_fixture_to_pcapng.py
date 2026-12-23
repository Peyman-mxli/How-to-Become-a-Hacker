"""Educational conversion of the Section 9 synthetic classic-PCAP layout to PCAPNG.
Not a general forensic converter; no network I/O; refuses overwrite.
"""
import argparse
import struct
from pathlib import Path

def block(kind,body):
    if len(body)%4:
        raise ValueError("block body must align to four bytes")
    size=12+len(body)
    return struct.pack("<II",kind,size)+body+struct.pack("<I",size)

def convert(data):
    expected=(0xa1b2c3d4,2,4,0,0,65535,1)
    if len(data)<24 or struct.unpack_from("<IHHIIII",data)!=expected:
        raise ValueError("requires complete little-endian microsecond Ethernet fixture layout")
    blocks=[block(0x0A0D0D0A,struct.pack("<IHHq",0x1A2B3C4D,1,0,-1)),
            block(1,struct.pack("<HHI",1,0,65535))]
    pos=24; count=0
    while pos<len(data):
        if len(data)-pos<16:
            raise ValueError("truncated record header")
        sec,usec,cap,orig=struct.unpack_from("<IIII",data,pos); pos+=16
        if usec>=1000000 or cap!=orig or not(14<=cap<=65535) or pos+cap>len(data):
            raise ValueError("invalid or truncated packet")
        pkt=data[pos:pos+cap]; pos+=cap
        if pkt[12:14]!=b"\x08\x00":
            raise ValueError("requires fictional Ethernet IPv4 packets")
        ts=sec*1000000+usec
        pad=b"\x00"*((-cap)%4)
        body=struct.pack("<IIIII",0,ts>>32,ts&0xffffffff,cap,orig)+pkt+pad
        blocks.append(block(6,body)); count+=1
    if count!=17:
        raise ValueError("expected 17 packet Section 9 fixture layout")
    return b"".join(blocks),count

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path); p.add_argument("output",type=Path)
    a=p.parse_args()
    try:
        result,count=convert(a.input.read_bytes())
        with a.output.open("xb") as out: out.write(result)
    except (ValueError,OSError,struct.error) as exc: p.error(str(exc))
    print(f"Wrote minimal PCAPNG with {count} packet blocks ({len(result)} bytes)")

if __name__=="__main__": main()
