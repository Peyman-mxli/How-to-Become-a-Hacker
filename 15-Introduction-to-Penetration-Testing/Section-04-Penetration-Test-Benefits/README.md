# Section 04 expanded classroom — Penetration Test Benefits

[Numbered lesson](../04-Penetration-Test-Benefits.md) | [Module index](../README.md)

## Learning path

- [Security posture and defense in depth](Technical-Guides/01-Security-Posture.md)
- [Compliance and risk management](Technical-Guides/02-Compliance-and-Risk.md)
- [Cost, risk and prioritization](Technical-Guides/03-Cost-and-Prioritization.md)
- [Business continuity, recovery and reputation](Technical-Guides/04-Continuity-and-Recovery.md)
- [Validating security controls](Technical-Guides/05-Control-Validation.md)
- [Continuous improvement and retesting](Technical-Guides/06-Continuous-Improvement.md)
- [Trust and competitive value](Technical-Guides/07-Trust-and-Competitive-Value.md)
- [Source evidence, ethics and limitations](Technical-Guides/08-Source-Evidence-and-Limits.md)

## Visual resources

![Original eight-panel diagram](Visuals/benefits.svg)

[Offline interactive classroom](Visuals/classroom.html): three views for cost sensitivity, evidence coverage and RTO/RPO. Save and open locally; GitHub source preview may not execute HTML.

## Practical learning resources

- [Command reference](Command-Reference.md)
- [Evidence worksheet](Evidence-Worksheet.md)
- [Seven original worked scenarios](Extra-Examples/README.md)
- [Three deep dives](Deep-Dives/README.md)
- [14-question practice exam](Review-and-Exam/Practice-Exam.md)
- [Explained solutions and rubric](Review-and-Exam/Explained-Solutions.md)
- [Python analyzer](Tools/analyze_controls.py) and [fictional CSV](Tools/mock-controls.csv)

## Optional local walkthrough

From this folder, run `python3 Tools/analyze_controls.py Tools/mock-controls.csv` if Python is already available. Expected fictional output:

```text
Planned: 7; authorized: 6; observed: 4
pass: 3; fail: 1; untested: 2; excluded: 1
Authorized coverage: 66.67%
Observed pass rate: 75.00%
```

Seven planned includes the excluded integration. Six authorized includes two not yet observed. Four observed contains three passes and one failure. Neither metric is an organizational security score. Compare with the offline classroom; do not treat the synthetic file as real evidence. The program reads input without modifying it.

## Status and boundaries

No HTB questions or mandatory practical were present in the supplied section. 10 available XP, not verified earned. No real user data, live target, real project modification, installation or paid purchase. Only original educational examples. Refer to the numbered lesson for source limitations and references.
