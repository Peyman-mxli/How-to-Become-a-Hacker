"""Generate five fictional Ethernet/IPv4/TCP packets; no network I/O."""
import argparse
import struct
from ipaddress import IPv4Address
from pathlib import Path

def checksum(data):
    if len(data) % 2:
        data += b"\0"
    value = sum(struct.unpack("!%dH" % (len(data)//2), data))
    while value >> 16:
        value = (value & 0xffff) + (value >> 16)
    return (~value) & 0xffff

def packet(reverse, seq, ack, flags, payload, identification):
    client = IPv4Address("192.0.2.10").packed
    server = IPv4Address("198.51.100.20").packed
    a, b = (server, client) if reverse else (client, server)
    cm, sm = bytes.fromhex("02000000000a"), bytes.fromhex("020000000014")
    src, dst = (sm, cm) if reverse else (cm, sm)
    sport, dport = (8080, 53000) if reverse else (53000, 8080)
    tcp = struct.pack("!HHIIHHHH", sport, dport, seq, ack, (5<<12)|flags, 4096, 0, 0)
    pseudo = a+b+struct.pack("!BBH", 0, 6, len(tcp)+len(payload))
    tcp = tcp[:16]+struct.pack("!H", checksum(pseudo+tcp+payload))+tcp[18:]
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20+len(tcp)+len(payload), identification, 0x4000, 64, 6, 0, a, b)
    ip = ip[:10]+struct.pack("!H", checksum(ip))+ip[12:]
    return dst+src+b"\x08\x00"+ip+tcp+payload

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    states = [(False,100000,0,2,b""),(True,900000,100001,18,b""),(False,100001,900001,16,b""),(False,100001,900001,24,b"HELLO"),(True,900001,100006,16,b"")]
    try:
        with args.output.open("xb") as f:
            f.write(struct.pack("<IHHIIII", 0xa1b2c3d4,2,4,0,0,65535,1))
            for i,state in enumerate(states,1):
                frame=packet(*state,i)
                f.write(struct.pack("<IIII",1700000000,i*1000,len(frame),len(frame)))
                f.write(frame)
    except FileExistsError:
        parser.error("refusing to overwrite existing file")
    print("5 fictional frames written")
if __name__ == "__main__":
    main()
