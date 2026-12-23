#!/usr/bin/env python3
"""Create only a synthetic offline classic PCAP; never transmit packets."""
import argparse
import ipaddress
import struct
from pathlib import Path

CLIENT = "192.0.2.10"
SERVER = "192.0.2.20"
DNS = "192.0.2.53"
MAC = {CLIENT: bytes.fromhex("020000000010"),
       SERVER: bytes.fromhex("020000000020"),
       DNS: bytes.fromhex("020000000053")}

def checksum(data):
    if len(data) % 2:
        data += b"\x00"
    total = sum(struct.unpack("!" + "H" * (len(data) // 2), data))
    while total >> 16:
        total = (total & 0xffff) + (total >> 16)
    return (~total) & 0xffff

def ipbytes(address):
    return ipaddress.IPv4Address(address).packed

def pseudo(src, dst, proto, data):
    return ipbytes(src) + ipbytes(dst) + struct.pack("!BBH", 0, proto, len(data)) + data

def ethernet_ipv4(src, dst, proto, payload, ident):
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(payload), ident,
                     0x4000, 64, proto, 0, ipbytes(src), ipbytes(dst))
    ip = ip[:10] + struct.pack("!H", checksum(ip)) + ip[12:]
    frame = MAC[dst] + MAC[src] + b"\x08\x00" + ip + payload
    return frame.ljust(60, b"\x00")

def tcp(src, dst, sport, dport, seq, ack, flags, ident, payload=b""):
    header = struct.pack("!HHIIBBHHH", sport, dport, seq, ack, 0x50, flags,
                         65535, 0, 0)
    csum = checksum(pseudo(src, dst, 6, header + payload))
    segment = header[:16] + struct.pack("!H", csum) + header[18:] + payload
    return ethernet_ipv4(src, dst, 6, segment, ident)

def dns_query():
    # Transaction, standard recursion-desired query, one question; no answers.
    data = struct.pack("!HHHHHH", 0x1234, 0x0100, 1, 0, 0, 0)
    data += b"\x04demo\x07example\x00" + struct.pack("!HH", 1, 1)
    udp = struct.pack("!HHHH", 53000, 53, len(data) + 8, 0) + data
    csum = checksum(pseudo(CLIENT, DNS, 17, udp)) or 0xffff
    udp = udp[:6] + struct.pack("!H", csum) + udp[8:]
    return ethernet_ipv4(CLIENT, DNS, 17, udp, 6)

def records():
    req = b"GET /health HTTP/1.1\r\nHost: demo.example\r\n\r\n"
    response = b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\n\r\nOK"
    frames = [
        tcp(CLIENT, SERVER, 50000, 80, 100, 0, 0x02, 1),
        tcp(SERVER, CLIENT, 80, 50000, 900, 101, 0x12, 2),
        tcp(CLIENT, SERVER, 50000, 80, 101, 901, 0x10, 3),
        tcp(CLIENT, SERVER, 50000, 80, 101, 901, 0x18, 4, req),
        tcp(SERVER, CLIENT, 80, 50000, 901, 101 + len(req), 0x18, 5, response),
        dns_query(),
    ]
    for i, port in enumerate((8080, 8443, 9000), start=7):
        frames.append(tcp(CLIENT, SERVER, 50000 + i, port, 1000 + i, 0, 0x02, i))
    return frames

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    frames = records()
    with args.output.open("xb") as f:
        f.write(struct.pack("<IHHIIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
        for i, frame in enumerate(frames):
            f.write(struct.pack("<IIII", 1767225600, i * 100000, len(frame), len(frame)))
            f.write(frame)
    print(f"Wrote {len(frames)} synthetic frames ({args.output.stat().st_size} bytes).")

if __name__ == "__main__":
    main()
