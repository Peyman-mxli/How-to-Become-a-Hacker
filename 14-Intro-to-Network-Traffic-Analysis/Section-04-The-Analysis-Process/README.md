# Section 04 classroom — The Analysis Process

[Module index](../README.md) | [Core lesson](../04-The-Analysis-Process.md)

Original English-only technical learning materials. The source section is conceptual; these are independent optional lab resources, not an HTB assessment.

1. [Analysis lifecycle and operational troubleshooting](01-Analysis-Lifecycle.md)
2. [Authorization, privacy and evidence integrity](02-Authorization-and-Evidence.md)
3. [Passive capture, SPAN, TAP and wireless visibility](03-Passive-Capture-SPAN-TAP.md)
4. [Inline placement, network TAPs and resilient architecture](04-Inline-Sensors-and-Placement.md)
5. [Capture tools, installation and filtering](05-Capture-Tools-and-Filters.md)
6. [Capture capacity, storage and evidence quality](06-Capacity-and-Storage.md)
7. [Baselines, role-aware flows and quantitative triage](07-Baselines-and-Top-Talkers.md)
8. [IDS, IPS, SIEM and manual incident triage](08-Alert-Correlation-and-Response.md)

## Command, visual and interactive resources

- [Command reference](Command-Reference.md)
- [Eight-panel visual atlas](Analysis-Process-Atlas.svg)
- [Offline interactive classroom](Analysis-Process-Interactive.html) — download the raw HTML and open locally; no external dependencies. GitHub may only show source.
- [Baseline CSV](baseline.csv), [observed CSV](observed.csv), [Python comparison script](compare_flows.py)

![Analysis workflow and observations](Analysis-Process-Atlas.svg)

## Optional practice — reproduce the fictional flow analysis

Download the three raw CSV/script files into a private local directory. All addresses are documentation-only examples from 192.0.2.0/24. Each row summarizes directional bytes for one 60-second observation window; rows with identical keys are aggregated. Roles: .10/.11/.12 workstation, .100 application server, .120 file server, .130 backup target. The dataset has no packet payload, authentication, device logs or real user identity.

```bash
python3 --version
python3 compare_flows.py baseline.csv observed.csv --ratio 3 --min-bytes 1000
```
Expected: two NEW findings (workstation peer flows), one INCREASE finding (backup target, 4.50x), and top sender .100 at 900000 bytes. Workstation .10 totals 162000 bytes; .11 totals 41000; .12 totals 52000. The script compares a single window, not a statistical production baseline. The ratio is a configurable demonstration threshold. No network interface is accessed, no dependencies beyond Python standard library and no elevated privilege. Change the threshold and validate the aggregate. Save a fictional ticket listing alternative hypotheses and missing evidence. Delete only disposable output when finished; input files are untouched.

## Additional worked practice and assessment

- [Worked examples, in separate topic folders](Extra-Examples/README.md)
- [Original practice exam](Review-and-Exam/Exam.md)
- [Explained model answers and reasoning](Review-and-Exam/Answer-Key.md)

Optional, original material; no HTB XP or platform completion is implied.
