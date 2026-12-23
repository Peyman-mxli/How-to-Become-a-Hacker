"""Offline decision classifier for synthetic scenarios; not an authorization system."""
import csv
import sys
from collections import Counter
from pathlib import Path

FIELDS = ["id", "asset", "method", "window", "impact", "data"]

def classify(row):
    if row["impact"] == "yes":
        return "stop", "observed impact: stop and escalate"
    if row["data"] == "unexpected":
        return "stop", "unexpected sensitive evidence: stop and escalate"
    checks = [row[name] for name in ("asset", "method", "window")]
    if "no" in checks:
        return "deny", "explicit exclusion or expired/denied permission"
    if "unknown" in checks:
        return "pause", "clarify written authorization"
    return "proceed", "fictional checks satisfied; remain within safeguards"

def analyze(path):
    cases = []
    seen = set()
    with Path(path).open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("unexpected schema")
        for row in reader:
            if None in row or any(value is None or not value for value in row.values()):
                raise ValueError("missing or extra field")
            if row["id"] in seen:
                raise ValueError("duplicate id: " + row["id"])
            seen.add(row["id"])
            if any(row[key] not in {"yes", "no", "unknown"} for key in ("asset", "method", "window")):
                raise ValueError("invalid authorization status")
            if row["impact"] not in {"yes", "no"}:
                raise ValueError("invalid impact status")
            if row["data"] not in {"synthetic", "minimal-approved", "unexpected"}:
                raise ValueError("invalid data classification")
            cases.append((row["id"], *classify(row)))
    if not cases:
        raise ValueError("no records")
    return cases

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 analyze_ethics.py mock-decisions.csv", file=sys.stderr)
        return 2
    try:
        cases = analyze(sys.argv[1])
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print("Error: " + str(error), file=sys.stderr)
        return 2
    counts = Counter(decision for _, decision, _ in cases)
    for identifier, decision, reason in cases:
        print(f"{identifier}: {decision} — {reason}")
    print("Records:", len(cases))
    print("; ".join(f"{name}: {counts[name]}" for name in ("proceed", "pause", "deny", "stop")))
    return 0

if __name__ == "__main__":
    sys.exit(main())
