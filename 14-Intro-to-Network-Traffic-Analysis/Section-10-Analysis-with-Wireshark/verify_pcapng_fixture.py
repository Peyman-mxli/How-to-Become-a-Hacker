"""Independent verifier of the companion original PCAP and minimal PCAPNG fixture."""
import argparse
import struct
from pathlib import Path

def require(cond,msg):
    if not cond: raise ValueError(msg)

def original_records(data):
    require(len(data)>=24 and data[:4]==b"\xd4\xc3\xb2\xa1","unexpected input magic")
    require(struct.unpack_from("<HHIIII",data,4)==(2,4,0,0,65535,1),"unexpected original header")
    pos=24; records=[]
    while pos<len(data):
        require(pos+16<=len(data),"short record header")
        s,us,cap,orig=struct.unpack_from("<IIII",data,pos);pos+=16
        require(us<1000000 and cap==orig and 14<=cap<=65535 and pos+cap<=len(data),"short or inconsistent original packet")
        records.append((s*1000000+us,cap,orig,data[pos:pos+cap]));pos+=cap
    require(len(records)==17,"unexpected original record count")
    return records

def converted_records(data):
    i=0; kinds=[]; records=[]
    while i<len(data):
        require(i+12<=len(data),"short block header")
        kind,size=struct.unpack_from("<II",data,i)
        require(size>=12 and size%4==0 and i+size<=len(data),"bad block length")
        require(struct.unpack_from("<I",data,i+size-4)[0]==size,"block trailer mismatch")
        body=data[i+8:i+size-4]; i+=size; kinds.append(kind)
        if kind==0x0a0d0d0a:
            require(len(kinds)==1 and body==struct.pack("<IHHq",0x1a2b3c4d,1,0,-1),"wrong section block")
        elif kind==1:
            require(kinds==[0x0a0d0d0a,1] and body==struct.pack("<HHI",1,0,65535),"wrong interface block")
        elif kind==6:
            require(kinds[:2]==[0x0a0d0d0a,1] and len(body)>=20,"missing interface or EPB fields")
            iface,hi,lo,cap,orig=struct.unpack_from("<IIIII",body)
            align=(cap+3)&~3
            require(iface==0 and cap==orig and 14<=cap<=65535 and len(body)==20+align,"bad EPB layout")
            require(body[20+cap:]==bytes(align-cap),"bad alignment padding")
            records.append(((hi<<32)|lo,cap,orig,body[20:20+cap]))
        else: raise ValueError("unexpected block type")
    require(kinds==[0x0a0d0d0a,1]+[6]*17,"unexpected block sequence")
    return records

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pcap",type=Path);p.add_argument("pcapng",type=Path)
    a=p.parse_args()
    try:
        original=original_records(a.pcap.read_bytes()); derived=converted_records(a.pcapng.read_bytes())
        require(original==derived,"timestamps, lengths or packet bytes differ")
    except (ValueError,OSError,struct.error) as exc: p.error(str(exc))
    print(f"PASS: {len(original)} exact packet records, microsecond timestamps, lengths and bytes preserved")

if __name__=="__main__": main()
