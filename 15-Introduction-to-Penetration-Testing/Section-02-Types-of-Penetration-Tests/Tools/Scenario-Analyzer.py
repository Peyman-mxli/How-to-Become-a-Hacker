#!/usr/bin/env python3
"""Classify an original fictional assessment matrix; offline, read-only."""
import argparse
import csv
from collections import Counter
from pathlib import Path

FIELDS = ["case_id", "knowledge", "perspective", "expected", "observed"]
KNOWLEDGE = {"black", "gray", "white"}
PERSPECTIVES = {"external", "internal"}
DECISIONS = {"allow", "deny"}


def summarize(path):
    counts = Counter()
    combinations = Counter()
    ids = set()
    missing = []
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("unexpected CSV header")
        for row in reader:
            if None in row or any(row[field] is None for field in FIELDS):
                raise ValueError("malformed row")
            case = row["case_id"].strip()
            k, p = row["knowledge"], row["perspective"]
            expected, observed = row["expected"], row["observed"]
            if not case or case in ids:
                raise ValueError("missing or duplicate case ID")
            if k not in KNOWLEDGE or p not in PERSPECTIVES:
                raise ValueError("unknown classification")
            if expected not in DECISIONS or observed not in DECISIONS | {""}:
                raise ValueError("invalid policy value")
            ids.add(case)
            counts["planned"] += 1
            combinations[(k, p)] += 1
            if not observed:
                counts["unmeasured"] += 1
                missing.append(case)
            else:
                counts["observed"] += 1
                counts["matching" if expected == observed else "mismatching"] += 1
    if not counts["planned"]:
        raise ValueError("empty plan")
    return counts, combinations, missing


def percent(part, whole):
    return f"{100 * part / whole:.2f}%" if whole else "not measurable"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="local fictional assessment CSV")
    args = parser.parse_args()
    try:
        c, combinations, missing = summarize(args.csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Invalid fixture: {exc}\n")
    print(f"Planned cases: {c['planned']}")
    print(f"Observed: {c['observed']} ({percent(c['observed'], c['planned'])} of planned)")
    print(f"Matching: {c['matching']} ({percent(c['matching'], c['observed'])} of observed)")
    print(f"Mismatching: {c['mismatching']}")
    print(f"Unmeasured: {c['unmeasured']}")
    print("Unmeasured IDs: " + (", ".join(missing) or "none"))
    print("Knowledge/perspective pairs:")
    for (knowledge, perspective), count in sorted(combinations.items()):
        print(f"  {knowledge}/{perspective}: {count}")
    print("Synthetic data only; no real target or HTB result is assessed.")


if __name__ == "__main__":
    main()
