# Section 08 expanded classroom — Structure of a Penetration Test

[Numbered lesson](../08-Structure-of-a-Penetration-Test.md) | [Module index](../README.md)

## Nine technical guides
- [Pre-engagement: written scope and decision gates](Technical-Guides/01-Pre-Engagement.md)
- [Passive and active reconnaissance concepts](Technical-Guides/02-Information-Gathering.md)
- [Prioritized candidate and evidence review](Technical-Guides/03-Vulnerability-Assessment.md)
- [Minimum proof under the rules of engagement](Technical-Guides/04-Controlled-Validation.md)
- [Impact after initial access: a defensive assessment](Technical-Guides/05-Post-Exploitation.md)
- [Trust boundaries and lateral movement defenses](Technical-Guides/06-Lateral-Movement.md)
- [Evidence suitable for safe reproduction](Technical-Guides/07-Proof-of-Concept.md)
- [Communicate results and close the engagement](Technical-Guides/08-Post-Engagement.md)
- [Remediation support and independent retesting](Technical-Guides/09-Remediation-and-Retest.md)

## Visual resources

![Nine original lifecycle panels](Visuals/lifecycle.svg)

[Offline interactive classroom](Visuals/classroom.html): authorization/safety gate, phase evidence readiness and fictional policy retest. Save and open locally; GitHub file preview may not execute HTML. No network dependencies.

## Optional classroom
- [Command reference](Command-Reference.md)
- [Evidence worksheet](Evidence-Worksheet.md)
- [Nine separate worked examples](Extra-Examples/README.md)
- [Three deep dives](Deep-Dives/README.md)
- [18 original review questions](Review-and-Exam/Practice-Exam.md) and [explained answers](Review-and-Exam/Explained-Solutions.md)
- [Read-only Python phase analyzer](Tools/analyze_phases.py) and [mock phase matrix](Tools/mock-phases.csv).

From this folder, use existing Python: `python3 Tools/analyze_phases.py Tools/mock-phases.csv`. Expected fictional result: 9 phases, 7 required, 5 evidence-ready, 2 pending, 2 excluded; 71.43% documentation readiness. The row-based metric does not establish real engagement completion or actual HTB credit.

No official question or required lab appeared in the supplied section. Section XP not visible. No live test, project changes, credentials, actual data, paid service or new installation. All examples are fictional and optional.
