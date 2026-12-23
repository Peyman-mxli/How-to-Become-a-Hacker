"""Compare approved fictional calendar dates. Does not determine legal compliance."""
import argparse
import csv
from datetime import date
from pathlib import Path

FIELDS = ["id", "trigger", "owner", "status", "due", "verified", "evidence"]
CATEGORIES = ("verified_on_time", "verified_late", "overdue", "due_today",
              "upcoming", "unresolved", "excluded")


def strict_date(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError("Use YYYY-MM-DD")
    return parsed


def summarize(path, as_of):
    counts = dict.fromkeys(CATEGORIES, 0)
    seen = set()
    with Path(path).open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        if rows.fieldnames != FIELDS:
            raise ValueError("Unexpected headers")
        for raw in rows:
            if None in raw or any(v is None for v in raw.values()):
                raise ValueError("Missing or extra field")
            row = {k: v.strip() for k, v in raw.items()}
            identifier = row["id"]
            if not identifier or not row["owner"] or identifier in seen:
                raise ValueError("Missing owner/ID or duplicate ID")
            seen.add(identifier)
            if row["trigger"] not in ("recurring", "change"):
                raise ValueError("Unknown trigger")
            state = row["status"]
            if state not in ("open", "verified", "unknown", "excluded"):
                raise ValueError("Unknown status")
            if state in ("unknown", "excluded"):
                if row["due"] or row["verified"] or row["evidence"]:
                    raise ValueError("Unknown/excluded case must not claim deadline or evidence")
                key = "unresolved" if state == "unknown" else "excluded"
            else:
                due = strict_date(row["due"])
                if state == "verified":
                    verified = strict_date(row["verified"])
                    if not row["evidence"] or verified > as_of:
                        raise ValueError("Missing evidence or future verification")
                    key = "verified_on_time" if verified <= due else "verified_late"
                else:
                    if row["verified"] or row["evidence"]:
                        raise ValueError("Open case must not claim verification")
                    key = "overdue" if due < as_of else ("due_today" if due == as_of else "upcoming")
            counts[key] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--as-of", required=True)
    args = parser.parse_args()
    try:
        as_of = strict_date(args.as_of)
        counts = summarize(args.csv_file, as_of)
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(f"As of: {as_of}; planned records: {sum(counts.values())}")
    for key, value in counts.items():
        print(f"{key}: {value}")
    print("Calendar classification only; not a compliance determination.")


if __name__ == "__main__":
    main()
