#!/usr/bin/env python3
"""Read-only fictional skills evidence validator; not a personal assessment."""
import argparse
import csv
from collections import Counter

SKILLS = {"networking", "os", "scripting", "web", "security", "tools",
          "analysis", "delivery", "ethics"}
STATES = ("pending", "studied", "practiced")

def analyze(path):
    seen = set()
    counts = Counter()
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != ["skill", "status", "evidence"]:
            raise ValueError("Expected skill,status,evidence header")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Malformed row")
            skill, status, evidence = (row[k].strip() for k in reader.fieldnames)
            if skill not in SKILLS or skill in seen:
                raise ValueError(f"Unknown or duplicate skill: {skill}")
            if status not in STATES:
                raise ValueError(f"Unknown status: {status}")
            if status != "pending" and not evidence:
                raise ValueError(f"Evidence reference missing for {skill}")
            seen.add(skill)
            counts[status] += 1
    if seen != SKILLS:
        raise ValueError("Missing skills: " + ", ".join(sorted(SKILLS - seen)))
    return counts

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_path", help="Path to fictional local CSV")
    args = p.parse_args()
    try:
        counts = analyze(args.csv_path)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        p.exit(2, f"Invalid input: {exc}\n")
    total = len(SKILLS)
    print(f"Skills: {total}")
    for state in STATES:
        print(f"{state.title()}: {counts[state]}")
    print(f"Documented or practiced: {counts['studied'] + counts['practiced']}/{total}")
    print(f"Practiced only: {counts['practiced']}/{total}")

if __name__ == "__main__":
    main()
