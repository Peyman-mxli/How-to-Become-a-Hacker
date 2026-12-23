# Section 09 expanded classroom — Prerequisites for a Penetration Test

[Lesson](../09-Prerequisites-for-a-Penetration-Test.md) | [Module](../README.md)

Study the nine preparation gates; build a fictional engagement package and analyze it without network access. The goal is to recognize missing evidence rather than infer permission.

![Nine readiness panels](Visuals/readiness-panels.svg)

## Technical guides

- [Authorization and the contract stack](Technical-Guides/01-Authorization-and-Contract-Stack.md)
- [Scope, exclusions and time windows](Technical-Guides/02-Scope-and-Time-Windows.md)
- [Technical intake and starting knowledge](Technical-Guides/03-Technical-Intake-and-Test-Models.md)
- [Communications, escalation and emergency stop](Technical-Guides/04-Communications-and-Stop-Procedures.md)
- [Testing environment and tool readiness](Technical-Guides/05-Testing-Environment-and-Tool-Readiness.md)
- [Backup, recovery and continuity](Technical-Guides/06-Backup-Recovery-and-Continuity.md)
- [Documentation and reporting design](Technical-Guides/07-Documentation-and-Reporting-Design.md)
- [Professional liability and insurance](Technical-Guides/08-Professional-Liability-and-Insurance.md)
- [Confidentiality and the evidence lifecycle](Technical-Guides/09-Confidentiality-and-Data-Lifecycle.md)

## Practical learning resources

- [Three-view offline classroom](Visuals/classroom.html) — readiness gate, scope/time decision, recovery comparison.
- [Command reference](Command-Reference.md) — local read-only commands with parameter explanations.
- [Evidence worksheet](Evidence-Worksheet.md) — checklist and sign-off template.
- [Worked examples](Extra-Examples/README.md) — fictional engagement decisions.
- [Deep dives](Deep-Dives/README.md) — change control, recovery and sensitive evidence.
- [Practice exam](Review-and-Exam/Practice-Exam.md) and [explained answers](Review-and-Exam/Explained-Solutions.md).
- [Python readiness analyzer](Tools/analyze_readiness.py) and [fictional CSV](Tools/mock-readiness.csv).

Suggested sequence: read authorization/scope guides, review the other seven gates, use the diagrams, complete the worksheet with fictional data, run the optional analyzer and compare with the expected summary, answer the original review exam and inspect the explanations. Record actual optional execution separately if performed. No assessment or mandatory lab appears in the supplied section.

All materials are original learning exercises, not legal templates, actual client records, or HTB solutions. A simulated readiness result is never actual authorization.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
