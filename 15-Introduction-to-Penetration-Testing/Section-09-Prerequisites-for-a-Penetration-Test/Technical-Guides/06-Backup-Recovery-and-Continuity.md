# Backup, recovery and continuity

[Classroom](../README.md)

Backups are a risk control, not permission to perform disruptive work. Owners should identify systems in scope and corresponding dependencies, verify recent usable recovery points, agree a recovery procedure and confirm who has access to execute it. Snapshot and backup capabilities vary: a snapshot on the same storage may share its failure domain.

RPO is a target for acceptable data loss expressed as time; RTO is a target for restoring service. Compare measured coverage and elapsed time with each target separately.

| Fictional tabletop input | Value |
|---|---|
| Incident time | 13:00 UTC |
| Last confirmed recovery point | 12:45 UTC |
| RPO target | 30 min |
| Recovery completed in rehearsal | 48 min |
| RTO target | 60 min |

The recovery-point gap is 15 minutes, within 30; the observed rehearsal is 48 minutes, within 60. These are illustrative rehearsal values, not evidence about any actual client. A successful backup job alone reveals neither recoverability nor restoration speed. Verify dependencies, keys, access, consistency, integrity and recovery runbooks through an owner-approved exercise. Never restore production data as a default training task. CISA recommends protected backups and tested restoration as resilience measures.

If recovery evidence is unavailable for a risky test, hold the affected activity or obtain an explicit safety plan from the owner. The tester should not treat a contract as approval to accept arbitrary operational risk.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
