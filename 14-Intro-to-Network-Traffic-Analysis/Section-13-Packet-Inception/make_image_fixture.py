#!/usr/bin/env python3
"""Original deterministic HTTP image fixture, no sockets or external dependencies.
Embedded image bytes are original 32x24 geometric drawings generated locally.
Reuse the portfolio's Section 3 synthetic Ethernet/IPv4/TCP implementation.
"""
import argparse
import base64
import hashlib
import ipaddress
import struct
from pathlib import Path

C, S = "192.0.2.10", "192.0.2.20"
MACS = {C: bytes.fromhex("020000000010"), S: bytes.fromhex("020000000020")}
JPEG = base64.b64decode("/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAUDBAQEAwUEBAQFBQUGBwwIBwcHBw8LCwkMEQ8SEhEPERETFhwXExQaFRERGCEYGh0dHx8fExciJCIeJBweHx7/2wBDAQUFBQcGBw4ICA4eFBEUHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh7/wAARCAAYACADASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwDq/i58RfGWg/EPU9K0rWPs9nB5Xlx/ZoX27oUY8shJ5JPWsrwb8UfHWoeL9GsLzXPNtrm/ghmT7JCNyNIoYZCZHBPSur+Jvwl8R+J/G+oa5YXukxW1z5WxZ5ZA42xIhyAhHVT3rzO78LeJvDXxD0/Q9ATTvEPia223/wBjtJGaO2EZVlNwzhFQHjA3AnK9N6Z9mLpcnS9jwJxxHtXa9rn1B4v8TaD4S0ZtY8RalFYWSusYdwzFnboqqoLMepwAeAT0BNcz4J1nx54n1+PWrvR4vDXhdEniWwv42OoXT7wEmZcAQjAOFJb+LhgyOvB6VpV9Z+Nb7xR4vOm+IPERkWOJpYGNtpwjbIS2QnjDDIc/N34LOW9I8N+KtQ1LWreynhtVjk3ZKKwPCk92PpXzazrCOqqMW227bddj6Z5ZiFT9o1pa+5la+3xD8W+IbrQtMil8H+HrK68m81RpFa81CIx5P2UAFYx83+szuBKkYZHjrpvAfgzw74J0aPTPD+nxW4CKs1wVBnuSuSGlcAFjlmPoMkAAYFFFes2efY5nV/DOtz6teTxWW6OSd3Q+agyCxIPWrfhTw/q9jr9tdXVp5cKb9zeYhxlCBwDnqaKK8OGQ4eFZVlJ3Tv0737HqyzatKm6bSta3X/M//9k=")
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAACAAAAAYCAIAAAAUMWhjAAAAvElEQVR4nGN8+u47Ay0BE01NZ2BgYIFQvjV9xKje3FJEjDJrF9+jezZD2NT3gbWLL5xkgPuAikZDANwHVLMAbjrcaKpZgNXhVLMAl8OpYAF+h1NqAUGHwwE5yZR40xlI9QFysOzO4/u2KRqPYi6/paRZ8O7EfrjRxOtiJKawQ4tP/A6HA2J9QFKIYwICkUyh6Qx4fEBkMifTAsodjtMCajkcuwVUdDi6BVR3OIoFtHA4HEAzGnItShMLaAcAjalRvBQZf4kAAAAASUVORK5CYII=")
IMAGES = {"training-grid.jpg": ("image/jpeg", JPEG), "training-grid.png": ("image/png", PNG)}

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
    def __init__(self, rows, cport, sport):
        self.rows=rows
        self.ports=(cport,sport)
        self.seq=[10000+cport,20000+sport]
        self.emit(0,2)
        self.emit(1,18)
        self.emit(0,16)

    def emit(self, side, flags, data=b""):
        other=1-side
        endpoints=(C,S)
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


def response(media_type, body):
    return (f"HTTP/1.1 200 OK\r\nServer: TrainingFixture/1\r\n"
            f"Content-Type: {media_type}\r\nContent-Length: {len(body)}\r\n"
            "Connection: close\r\n\r\n").encode("ascii") + body

def make_rows():
    rows = []
    for i, (name, (media, body)) in enumerate(IMAGES.items()):
        flow = Flow(rows, 54000 + i, 80)
        flow.send(0, f"GET /{name} HTTP/1.1\r\nHost: training.example\r\nConnection: close\r\n\r\n".encode("ascii"))
        flow.send(1, response(media, body))
        flow.close()
    event = b"event=training&account=demo-analyst"
    flow = Flow(rows, 54002, 80)
    flow.send(0, (f"POST /training-event HTTP/1.1\r\nHost: training.example\r\n"
                  f"Content-Type: application/x-www-form-urlencoded\r\nContent-Length: {len(event)}\r\n"
                  "Connection: close\r\n\r\n").encode("ascii") + event)
    flow.send(1, response("text/plain", b"Training event received\n"))
    flow.close()
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    args = parser.parse_args()
    if args.directory.exists():
        parser.error("output directory already exists")
    rows = make_rows()
    args.directory.mkdir()
    for name, (_, body) in IMAGES.items():
        with (args.directory / name).open("xb") as out:
            out.write(body)
        print(f"{name}: {len(body)} bytes, SHA-256 {hashlib.sha256(body).hexdigest()}")
    path = args.directory / "image-training.pcap"
    with path.open("xb") as out:
        out.write(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
        for i, frame in enumerate(rows):
            out.write(struct.pack("<IIII",1767225600+i//10,(i%10)*100000,len(frame),len(frame)))
            out.write(frame)
    print(f"{path.name}: {len(rows)} frames, {path.stat().st_size} bytes, SHA-256 {hashlib.sha256(path.read_bytes()).hexdigest()}")

if __name__ == "__main__":
    main()
