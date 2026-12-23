"""Audit an offline fictional phase evidence matrix. No real engagement is assessed."""
import sys
import csv
from pathlib import Path
from collections import Counter

PHASES = (
    "pre-engagement", "information-gathering", "vulnerability-assessment",
    "controlled-validation", "post-exploitation", "lateral-movement",
    "proof-of-concept", "post-engagement", "remediation-retesting",
)
FIELDS = ["phase", "required", "status", "evidence"]

def analyze(path):
    rows = {}
    with Path(path).open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("invalid schema")
        for row in reader:
            if None in row or any(item is None or not item for item in row.values()):
                raise ValueError("missing or extra field")
            phase, required, status, evidence = (row[key] for key in FIELDS)
            if phase not in PHASES or phase in rows:
                raise ValueError("unknown or duplicate phase")
            if required not in {"yes", "no"} or status not in {"ready", "pending", "excluded"}:
                raise ValueError("invalid status")
            if (required == "no") != (status == "excluded"):
                raise ValueError("required/excluded mismatch")
            if status == "ready" and not evidence.startswith("MOCK-"):
                raise ValueError("ready requires fictional evidence ID")
            if status != "ready" and evidence != "NA":
                raise ValueError("pending/excluded must not claim evidence")
            rows[phase] = status
    if set(rows) != set(PHASES):
        raise ValueError("all nine phases must be present")
    return rows

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 analyze_phases.py mock-phases.csv", file=sys.stderr)
        return 2
    try:
        rows = analyze(sys.argv[1])
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print("Error: " + str(error), file=sys.stderr)
        return 2
    counts = Counter(rows.values())
    required = len(rows) - counts["excluded"]
    for phase in PHASES:
        print(f"{phase}: {rows[phase]}")
    print(f"Phases: {len(rows)}; required: {required}; evidence-ready: {counts['ready']}; pending: {counts['pending']}; excluded: {counts['excluded']}")
    print("Required evidence readiness:", f"{100 * counts['ready'] / required:.2f}%" if required else "N/A")
    return 0

if __name__ == "__main__":
    sys.exit(main())
