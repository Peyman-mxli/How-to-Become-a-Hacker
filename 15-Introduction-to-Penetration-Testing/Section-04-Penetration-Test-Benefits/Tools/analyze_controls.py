"""Read-only analyzer for synthetic control-validation records (Python 3)."""
import argparse
import csv
from pathlib import Path

STATUSES = ("pass", "fail", "untested", "excluded")


def summarize(path):
    counts = dict.fromkeys(STATUSES, 0)
    seen = set()
    with Path(path).open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        if rows.fieldnames != ["id", "objective", "status"]:
            raise ValueError("Expected headers: id,objective,status")
        for row in rows:
            if None in row or any(v is None or not v.strip() for v in row.values()):
                raise ValueError("Missing or extra field")
            identifier = row["id"].strip()
            if identifier in seen:
                raise ValueError("Duplicate ID: " + identifier)
            seen.add(identifier)
            status = row["status"].strip()
            if status not in counts:
                raise ValueError("Unknown status: " + status)
            counts[status] += 1
    observed = counts["pass"] + counts["fail"]
    authorized = observed + counts["untested"]
    return counts, authorized, observed


def percent(numerator, denominator):
    return f"{100 * numerator / denominator:.2f}%" if denominator else "N/A"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to a fictional control CSV")
    args = parser.parse_args()
    try:
        counts, authorized, observed = summarize(args.csv_file)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(f"Planned: {sum(counts.values())}; authorized: {authorized}; observed: {observed}")
    print("; ".join(f"{k}: {v}" for k, v in counts.items()))
    print("Authorized coverage:", percent(observed, authorized))
    print("Observed pass rate:", percent(counts["pass"], observed))


if __name__ == "__main__":
    main()
