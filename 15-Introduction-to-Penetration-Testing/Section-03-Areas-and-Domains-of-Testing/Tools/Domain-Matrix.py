#!/usr/bin/env python3
"""Read-only fictional assessment matrix, with scope and evidence accounting."""
import argparse
import csv
from collections import Counter
from pathlib import Path

FIELDS = ["case_id", "primary", "related", "scope", "expected", "observed"]
DOMAINS = {"network", "web", "mobile", "cloud", "physical", "wireless", "software"}
DECISIONS = {"allow", "deny"}


def summarize(path):
    counts = Counter()
    primary = Counter()
    related = Counter()
    pending, excluded = [], []
    ids = set()
    with path.open(encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        if reader.fieldnames != FIELDS:
            raise ValueError("unexpected header")
        for row in reader:
            if None in row or any(row[field] is None for field in FIELDS):
                raise ValueError("malformed row")
            ident = row["case_id"].strip()
            main, context, scope = row["primary"], row["related"], row["scope"]
            expected, observed = row["expected"], row["observed"]
            if not ident or ident in ids:
                raise ValueError("missing or duplicate case ID")
            if main not in DOMAINS or context not in DOMAINS | {""} or context == main:
                raise ValueError("unknown or repeated domain")
            if scope not in {"authorized", "excluded"}:
                raise ValueError("unknown scope state")
            if expected not in DECISIONS or observed not in DECISIONS | {""}:
                raise ValueError("invalid decision")
            if scope == "excluded" and observed:
                raise ValueError("excluded case cannot have observation")
            ids.add(ident)
            counts["planned"] += 1
            if scope == "excluded":
                counts["excluded"] += 1
                excluded.append(ident)
                continue
            counts["authorized"] += 1
            primary[main] += 1
            if context:
                related[context] += 1
            if observed:
                counts["observed"] += 1
                counts["matching" if observed == expected else "mismatching"] += 1
            else:
                counts["pending"] += 1
                pending.append(ident)
    if not counts["planned"]:
        raise ValueError("empty plan")
    return counts, primary, related, pending, excluded


def ratio(part, total):
    return f"{100 * part / total:.2f}%" if total else "not measurable"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="local synthetic plan")
    args = parser.parse_args()
    try:
        c, primary, related, pending, excluded = summarize(args.csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Invalid plan: {exc}\n")
    print(f"Planned: {c['planned']}")
    print(f"Authorized: {c['authorized']}")
    print(f"Observed: {c['observed']} ({ratio(c['observed'], c['authorized'])} of authorized)")
    print(f"Matching: {c['matching']} ({ratio(c['matching'], c['observed'])} of observed)")
    print(f"Mismatching: {c['mismatching']}")
    print(f"Pending authorized: {c['pending']}")
    print(f"Excluded: {c['excluded']}")
    print("Pending IDs: " + (", ".join(pending) or "none"))
    print("Excluded IDs: " + (", ".join(excluded) or "none"))
    print("Authorized primary cases by domain:")
    for domain in sorted(DOMAINS):
        print(f"  {domain}: {primary[domain]}")
    print("Related-context mentions (not additional cases):")
    for domain in sorted(related):
        print(f"  {domain}: {related[domain]}")
    print("Fictional data only, no actual system assessed.")


if __name__ == "__main__":
    main()
