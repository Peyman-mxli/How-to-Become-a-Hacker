#!/usr/bin/env python3
"""Independent expected bytes for the original Section 3 fixture, not a PCAP extractor."""
import argparse
import hashlib
from pathlib import Path

PAYLOADS = {"health-body.bin": b"OK", "public.txt": b"sample\n"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    args = parser.parse_args()
    if args.directory.exists():
        parser.error("output directory already exists")
    args.directory.mkdir()
    for name, data in PAYLOADS.items():
        with (args.directory / name).open("xb") as out:
            out.write(data)
        print(f"{name}: {len(data)} bytes, SHA-256 {hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()
