"""Analyze fictional offline event records; no network activity."""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import datetime
from ipaddress import ip_address
from statistics import mean

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    counts = Counter()
    connections = defaultdict(list)
    allowed = {"GET_ONLY", "HTTP_RESPONSE", "FTP_REPLY", "CONNECTION"}
    try:
        with open(args.csv_path, encoding="utf-8", newline="") as source:
            for row in csv.DictReader(source):
                time = datetime.fromisoformat(row["time"].replace("Z", "+00:00"))
                if time.tzinfo is None or row["event"] not in allowed:
                    raise ValueError("invalid time zone or event")
                host, peer = str(ip_address(row["host"])), str(ip_address(row["peer"]))
                counts[row["event"]] += 1
                if row["event"] == "CONNECTION":
                    connections[host, peer].append(time)
    except (ValueError, KeyError, OSError, TypeError) as error:
        parser.error(str(error))
    for kind in sorted(counts):
        print(f"{kind}: {counts[kind]}")
    for (host, peer), times in sorted(connections.items()):
        times.sort()
        gaps = [(b-a).total_seconds() for a,b in zip(times,times[1:])]
        if gaps:
            print(f"{host} -> {peer}: gaps {gaps}; mean {mean(gaps):.2f} s")
    print("Observations only: neither transfer completion nor execution established.")

if __name__ == "__main__":
    main()
