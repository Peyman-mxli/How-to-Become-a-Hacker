"""Independent parser for the companion original fictional PCAP (not a general parser)."""
import argparse
import struct
from collections import Counter
from ipaddress import IPv4Address, IPv6Address
from pathlib import Path

def valid(data):
    if len(data)%2: data+=b"\0"
    n=sum(int.from_bytes(data[i:i+2],"big") for i in range(0,len(data),2))
    while n>>16: n=(n&65535)+(n>>16)
    return n==65535

def check(test,message):
    if not test: raise ValueError(message)

def decode_name(data,pos):
    labels=[]
    while True:
        n=data[pos]; pos+=1
        if n==0: return ".".join(labels),pos
        check(0<n<=63 and pos+n<=len(data),"invalid uncompressed name")
        labels.append(data[pos:pos+n].decode("ascii")); pos+=n

def verify(path):
    data=path.read_bytes()
    check(len(data)>=24 and struct.unpack_from("<IHHIIII",data)==(0xa1b2c3d4,2,4,0,0,65535,1),"unexpected PCAP header")
    pos=24; idx=0; counts=Counter(); queries={}; responses=[]; conversations={}
    methods=Counter(); codes=Counter(); banners=set(); urls=[]
    while pos<len(data):
        check(len(data)-pos>=16,"truncated record header")
        seconds,usec,cap,orig=struct.unpack_from("<IIII",data,pos); pos+=16
        frame=data[pos:pos+cap]; pos+=cap; idx+=1
        check(seconds==1700000000 and usec==idx*1000,"unexpected timestamp")
        check(cap==orig==len(frame) and len(frame)>=34 and frame[12:14]==b"\x08\x00","bad Ethernet record")
        iph=frame[14:34]; seg=frame[34:]
        check(iph[0]==0x45 and valid(iph) and int.from_bytes(iph[2:4],"big")==len(frame)-14,"bad IPv4")
        proto=iph[9]; counts[proto]+=1
        src=str(IPv4Address(iph[12:16])); dst=str(IPv4Address(iph[16:20]))
        pseudo=iph[12:20]+struct.pack("!BBH",0,proto,len(seg))
        check(valid(pseudo+seg),"bad transport checksum")
        sp,dp=struct.unpack_from("!HH",seg)
        if proto==17:
            check(len(seg)>=20 and int.from_bytes(seg[4:6],"big")==len(seg),"bad UDP")
            payload=seg[8:]
            tid,fl,qd,an,ns,ar=struct.unpack_from("!HHHHHH",payload)
            check((qd,ns,ar)==(1,0,0),"unexpected DNS sections")
            domain,p=decode_name(payload,12); typ,cl=struct.unpack_from("!HH",payload,p); p+=4
            check(cl==1,"bad DNS class")
            if not fl&0x8000:
                check(dp==53 and an==0 and p==len(payload),"bad query")
                queries[tid]=(src,dst,sp,domain,typ)
            else:
                check(sp==53 and an==1 and queries.get(tid)==(dst,src,dp,domain,typ),"unmatched DNS response")
                check(payload[p:p+2]==b"\xc0\x0c","unexpected DNS owner")
                rt,rc,ttl,n=struct.unpack_from("!HHIH",payload,p+2); answer=payload[p+12:]
                check((rt,rc,ttl,len(answer))==(typ,1,300,n),"bad DNS answer header")
                if typ==1: value=str(IPv4Address(answer))
                elif typ==28: value=str(IPv6Address(answer))
                elif typ==5:
                    value,end=decode_name(answer,0); check(end==len(answer),"bad CNAME")
                else: raise ValueError("unexpected record")
                responses.append((domain,typ,value))
        elif proto==6:
            check(len(seg)>=20 and seg[12]>>4==5,"bad TCP header")
            seq,ack=struct.unpack_from("!II",seg,4); fl=seg[13]; body=seg[20:]
            check((sp==80)!=(dp==80),"unexpected server port")
            client=dp if sp==80 else sp
            direction="server" if sp==80 else "client"
            conversations.setdefault(client,[]).append((idx,direction,fl,seq,ack,len(body)))
            if body:
                first,_,rest=body.partition(b"\r\n")
                if first.startswith(b"HTTP/"):
                    codes[first.split()[1].decode()]+=1
                    for line in rest.split(b"\r\n"):
                        if line.lower().startswith(b"server:"):
                            banners.add(line.split(b":",1)[1].strip().decode())
                else:
                    method,url,_=first.decode().split()
                    methods[method]+=1; urls.append(url)
        else: raise ValueError("unexpected transport")
    check(counts==Counter({6:11,17:6}) and idx==17,"unexpected frame totals")
    check(responses==[("portal.example",1,"198.51.100.20"),("portal.example",28,"2001:db8::20"),("alias.example",5,"portal.example")],"unexpected DNS values")
    check(set(conversations)=={51000,51001},"unexpected TCP tuples")
    a,b=conversations[51000],conversations[51001]
    check([x[2] for x in a]==[2,18,4],"aborted handshake not present")
    check([x[2] for x in b[:3]]==[2,18,16],"completed handshake not present")
    check(b[1][4]==b[0][3]+1 and b[2][3]==b[0][3]+1 and b[2][4]==b[1][3]+1,"wrong handshake arithmetic")
    nxt={"client":b[0][3]+1,"server":b[1][3]+1}
    for _,direction,fl,seq,ack,n in b[2:]:
        other="server" if direction=="client" else "client"
        check(seq==nxt[direction] and ack==nxt[other] and fl&16,"wrong data sequence/ack")
        nxt[direction]+=n
    check(methods==Counter({"GET":1,"POST":1}) and codes==Counter({"200":1,"201":1}) and urls==["/health","/report"] and banners=={"TrainingHTTP/1.0"},"unexpected HTTP metadata")
    return len(data),a[0][0],b[0][0],b[2][0]

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input",type=Path); a=p.parse_args()
    try: size,attempt,start,complete=verify(a.input)
    except (ValueError, OSError, struct.error, IndexError) as exc: p.error(str(exc))
    print(f"PASS: {size} bytes; 17 frames (6 DNS, 11 TCP), field/checksum validation")
    print(f"Aborted attempt frame {attempt}; first complete conversation SYN frame {start}, final ACK frame {complete}")
    print("DNS A/AAAA/CNAME; HTTP GET/POST; 200/201; fictional server banner validated")

if __name__=="__main__": main()
