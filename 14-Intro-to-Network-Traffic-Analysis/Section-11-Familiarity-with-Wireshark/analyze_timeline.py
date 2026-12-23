"""Analyze an original fictional sequential browser timing CSV (no network, no PCAP parsing).
Milliseconds are observations in a simplified model; largest stage is not proof of cause.
"""
import argparse
import csv
from pathlib import Path

FIELDS=("case","dns_start_ms","dns_end_ms","syn_ms","ack_ms","tls_start_ms",
        "tls_end_ms","request_ms","first_response_ms")
STAGES=(("DNS","dns_start_ms","dns_end_ms"),
        ("TCP","syn_ms","ack_ms"),
        ("TLS","tls_start_ms","tls_end_ms"),
        ("Request to first response","request_ms","first_response_ms"))

def values(row):
    times={}
    for field in FIELDS[1:]:
        val=row[field].strip()
        if not val: times[field]=None; continue
        n=int(val)
        if n<0: raise ValueError(f"{field}: negative time")
        times[field]=n
    if times["dns_start_ms"] is None: raise ValueError("missing initial observation")
    seq=[t for t in times.values() if t is not None]
    if seq!=sorted(seq): raise ValueError("timestamps go backwards")
    return times

def analyze(row):
    name=row["case"].strip()
    if not name: raise ValueError("empty case name")
    times=values(row)
    phases={}
    for label,start,end in STAGES:
        a,b=times[start],times[end]
        if a is None and b is not None: raise ValueError(f"{label}: end without start")
        if a is not None and b is not None: phases[label]=b-a
    completed=times["first_response_ms"] is not None
    if completed:
        if any(times[x] is None for x in ("dns_end_ms","syn_ms","ack_ms","request_ms")):
            raise ValueError("completed case missing preceding stage")
        if times["tls_start_ms"] is not None and times["tls_end_ms"] is None:
            raise ValueError("completed case has unfinished TLS stage")
    if not completed:
        return name,phases,None,[]
    total=times["first_response_ms"]-times["dns_start_ms"]
    max_duration=max(phases.values())
    longest=[label for label,n in phases.items() if n==max_duration]
    return name,phases,total,longest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path);a=p.parse_args()
    try:
        with a.input.open(newline="",encoding="utf-8") as fi:
            reader=csv.DictReader(fi)
            if tuple(reader.fieldnames or ())!=FIELDS: raise ValueError("unexpected schema")
            seen=set()
            for row in reader:
                if None in row or any(v is None for v in row.values()):
                    raise ValueError("malformed row width")
                name,phases,total,longest=analyze(row)
                if name in seen: raise ValueError("duplicate case")
                seen.add(name)
                text=", ".join(f"{k}={v} ms" for k,v in phases.items())
                if total is None: print(f"{name}: {text}; incomplete: no first response observed")
                else: print(f"{name}: {text}; elapsed={total} ms; largest observed stage={', '.join(longest)}")
            if not seen: raise ValueError("no cases")
    except (OSError,ValueError,csv.Error) as exc: p.error(str(exc))
    print("Fictional sequential model only; gaps, parallelism, missing data and capture placement can affect real observations.")

if __name__=="__main__": main()
