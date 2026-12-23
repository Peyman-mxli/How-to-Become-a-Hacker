#!/usr/bin/env python3
"""Compare two single-window synthetic directional flow CSVs, offline."""
import argparse
import csv
import ipaddress
import math
from collections import Counter

FIELDS = ["window_seconds", "source", "destination", "transport", "destination_port", "bytes"]

def read_flows(path):
    counts = Counter()
    windows = set()
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"{path}: unexpected header")
        for line, row in enumerate(reader, 2):
            try:
                if None in row or any(v is None for v in row.values()):
                    raise ValueError("invalid row length")
                window = int(row["window_seconds"])
                src = str(ipaddress.ip_address(row["source"]))
                dst = str(ipaddress.ip_address(row["destination"]))
                proto = row["transport"]
                port = int(row["destination_port"])
                volume = int(row["bytes"])
                if window <= 0 or proto not in {"TCP", "UDP"} or not 0 <= port <= 65535 or volume < 0:
                    raise ValueError("invalid window, transport, port or bytes")
            except ValueError as exc:
                raise ValueError(f"{path}:{line}: {exc}") from exc
            windows.add(window)
            counts[(src, dst, proto, port)] += volume
    if len(windows) != 1:
        raise ValueError(f"{path}: expected one nonempty fixed-duration window")
    return windows.pop(), counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline")
    parser.add_argument("observed")
    parser.add_argument("--ratio", type=float, default=3)
    parser.add_argument("--min-bytes", type=int, default=1000)
    args = parser.parse_args()
    if not math.isfinite(args.ratio) or args.ratio <= 1 or args.min_bytes < 0:
        parser.error("ratio must be finite and > 1; min-bytes must be nonnegative")
    try:
        seconds, base = read_flows(args.baseline)
        current_seconds, current = read_flows(args.observed)
        if seconds != current_seconds:
            raise ValueError("window durations differ; compare equivalent windows")
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"Comparison window: {seconds} seconds")
    print("FINDINGS (review candidates, not verdicts)")
    for key, volume in sorted(current.items()):
        label = f"{key[0]} -> {key[1]} {key[2]}/{key[3]}"
        if key not in base:
            print(f"NEW {label}: {volume} bytes")
        elif base[key] == 0:
            if volume > 0:
                print(f"ZERO_REFERENCE {label}: {volume} bytes")
        elif volume >= args.min_bytes and volume / base[key] >= args.ratio:
            print(f"INCREASE {label}: {volume} vs {base[key]} bytes ({volume/base[key]:.2f}x)")
    sent = Counter()
    for (src, _, _, _), volume in current.items():
        sent[src] += volume
    print("TOP SENDERS (bytes)")
    for host, volume in sorted(sent.items(), key=lambda pair: (-pair[1], pair[0])):
        print(f"{host}: {volume}")

if __name__ == "__main__":
    main()
