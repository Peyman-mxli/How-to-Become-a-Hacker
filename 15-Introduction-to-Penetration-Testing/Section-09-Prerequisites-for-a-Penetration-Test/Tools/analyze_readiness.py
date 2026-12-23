#!/usr/bin/env python3
"""Read-only synthetic pre-engagement checklist validator. Never grants permission."""
import argparse
import csv
from collections import Counter

GATES = {"authorization", "scope", "technical_context", "communication",
         "environment", "recovery", "reporting", "liability", "confidentiality"}
STATES = {"pass", "pending", "fail"}

def analyze(path):
    seen = set()
    counts = Counter()
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != ["gate", "status", "evidence"]:
            raise ValueError("Expected gate,status,evidence header")
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("Malformed row")
            gate, status, evidence = (row[k].strip() for k in reader.fieldnames)
            if gate not in GATES or gate in seen:
                raise ValueError(f"Unknown or duplicate gate: {gate}")
            if status not in STATES:
                raise ValueError(f"Unknown status: {status}")
            if status in {"pass", "fail"} and not evidence:
                raise ValueError(f"Evidence reference required for {gate}")
            seen.add(gate)
            counts[status] += 1
    if seen != GATES:
        raise ValueError("Missing gates: " + ", ".join(sorted(GATES - seen)))
    return counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="Path to fictional local CSV")
    args = parser.parse_args()
    try:
        counts = analyze(args.csv_path)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(f"Gates: {len(GATES)}")
    for state in ("pass", "pending", "fail"):
        print(f"{state.title()}: {counts[state]}")
    decision = "READY FOR HUMAN REVIEW (not authorization)" if counts["pass"] == len(GATES) else "HOLD"
    print(f"Decision: {decision}")

if __name__ == "__main__":
    main()
