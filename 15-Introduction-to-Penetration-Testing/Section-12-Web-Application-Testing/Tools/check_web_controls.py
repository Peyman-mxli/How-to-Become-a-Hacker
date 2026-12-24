#!/usr/bin/env python3
"""Offline fictional control regression checks. Does not connect to a target."""
import argparse
import html
import json
import sqlite3

def validate(cases):
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected nonempty list of cases")
    ids = set()
    for c in cases:
        if not isinstance(c, dict) or not isinstance(c.get("id"), str) or not c["id"] or c["id"] in ids:
            raise ValueError("Missing or duplicate case ID")
        ids.add(c["id"])
        kind = c.get("kind")
        if kind == "sql":
            if set(c) != {"id", "kind", "name", "expected"} or not isinstance(c["name"], str) or not (c["expected"] is None or isinstance(c["expected"], str)):
                raise ValueError("Invalid SQL case")
        elif kind == "text":
            if set(c) != {"id", "kind", "value", "expected"} or not isinstance(c["value"], str) or not isinstance(c["expected"], str):
                raise ValueError("Invalid text case")
        elif kind == "policy":
            if (set(c) != {"id", "kind", "authenticated", "role", "relation", "expected"}
                    or type(c["authenticated"]) is not bool or type(c["expected"]) is not bool
                    or not isinstance(c["role"], str) or not isinstance(c["relation"], str)
                    or c["role"] not in {"anonymous", "learner", "instructor", "unknown"}
                    or c["relation"] not in {"own", "assigned", "other"}):
                raise ValueError("Invalid policy case")
        else:
            raise ValueError("Unknown case kind")

def policy(authenticated, role, relation):
    # Toy policy only. Real role/relationship must come from trusted server context.
    return authenticated and ((role == "learner" and relation == "own")
                              or (role == "instructor" and relation == "assigned"))

def check(cases):
    validate(cases)
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE courses (name TEXT PRIMARY KEY, title TEXT NOT NULL)")
        db.executemany("INSERT INTO courses VALUES (?, ?)",
                       [("O'Reilly", "Python Basics"), ("Research & Review", "Research Topics")])
        passed = 0
        for c in cases:
            if c["kind"] == "sql":
                row = db.execute("SELECT title FROM courses WHERE name = ?", (c["name"],)).fetchone()
                actual = row[0] if row else None
            elif c["kind"] == "text":
                actual = html.escape(c["value"], quote=True)
            else:
                actual = policy(c["authenticated"], c["role"], c["relation"])
            ok = actual == c["expected"]
            passed += int(ok)
            print(f"{'PASS' if ok else 'FAIL'} {c['id']}")
        return passed
    finally:
        db.close()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fixture", help="Fictional local JSON case file")
    args = p.parse_args()
    try:
        with open(args.fixture, encoding="utf-8") as handle:
            cases = json.load(handle)
        passed = check(cases)
    except (OSError, UnicodeError, ValueError, sqlite3.Error) as exc:
        p.exit(2, f"Invalid input: {exc}\n")
    print(f"Passed: {passed}/{len(cases)}")
    return 0 if passed == len(cases) else 1

if __name__ == "__main__":
    raise SystemExit(main())
