#!/usr/bin/env python3
"""Summarize only a supplied fictional JSONL event file, never query a network."""
import argparse
from collections import Counter
import json
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path)
    args=parser.parse_args()
    counts=Counter()
    with args.file.open(encoding="utf-8") as stream:
        for line in stream:
            e=json.loads(line)
            if e["result"] not in {"failure","success"}:
                raise ValueError("unexpected result")
            counts[(e["source"],e["target"],e["result"])]+=1
    for (src,dst,result),num in sorted(counts.items()):
        print(f"{src} -> {dst}: {result} = {num}")
    print("Observation only: correlate role, time and authorized change context.")

if __name__=="__main__":
    main()
