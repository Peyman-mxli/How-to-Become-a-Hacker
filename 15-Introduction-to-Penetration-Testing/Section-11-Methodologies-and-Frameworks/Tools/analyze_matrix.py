#!/usr/bin/env python3
"""Validate a fictional methodology test matrix, without modifying inputs."""
import argparse
import csv
from collections import Counter

STATES = ("planned", "observed", "inconclusive", "excluded")
HEADER = ["test_id", "reference", "status", "evidence_or_reason"]

def analyze(path):
    seen = set()
    counts = Counter()
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != HEADER:
            raise ValueError("Unexpected CSV header")
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("Malformed row")
            key, ref, state, evidence = (row[k].strip() for k in HEADER)
            if not key or key in seen or not ref:
                raise ValueError("Missing reference/ID or duplicate ID")
            if state not in STATES:
                raise ValueError("Unknown status")
            if state != "planned" and not evidence:
                raise ValueError(f"Evidence or reason required for {key}")
            seen.add(key)
            counts[state] += 1
    return counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="Path to fictional CSV")
    args = parser.parse_args()
    try:
        counts = analyze(args.csv_path)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    total = sum(counts.values())
    eligible = total - counts["excluded"]
    print(f"Rows: {total}")
    for state in STATES:
        print(f"{state.title()}: {counts[state]}")
    print(f"Non-excluded: {eligible}")
    ratio = f"{100 * counts['observed'] / eligible:.2f}%" if eligible else "N/A"
    print(f"Evidence-attached coverage: {ratio}")

if __name__ == "__main__":
    main()
