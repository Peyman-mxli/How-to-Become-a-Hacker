# Scope, exclusions and time windows

[Classroom](../README.md)

Create an asset register before accepting any technical task. Include asset identifier, owner, environment, exact name/address/range, permitted activities, prohibited activities, dependencies and approval reference. Separate the target list from the technique list: permission to assess a web application does not imply permission for load tests, phishing, physical access or unrelated infrastructure.

| Asset (fictional) | Environment | Authorization | Outcome |
|---|---|---|---|
| app.training.example | Isolated staging | Read-only manual review | Candidate only after readiness gates pass |
| database.training.example | Synthetic staging | Configuration review | No modification |
| production.training.example | Production | Explicitly excluded | Do not contact |
| shared payment provider | Third party | Unknown | Do not contact |

Use stable asset identifiers and verify ownership when addresses, DNS or hosting change. A wildcard does not necessarily establish authority over every delegated host. Address ranges need explicit exclusions; redirects, shared IPs and discovered services do not expand permission. A maintenance slot requires start/end with timezone and date, not merely “after hours.” Record both UTC and client-local times; respect the stricter bound if an approval expires earlier. Schedule around backups, peak usage, migrations and staffing.

**Example:** approved UTC window 02:00–04:00, exclusive end; at 04:00 a new action is not allowed. Stop with enough time for safe closeout rather than letting a long operation overrun. An extension requires documented approval before the old window closes. If uncertain, hold—not guess.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
