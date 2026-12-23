# Evidence, reporting and retest

[Classroom](README.md)

Document the difference between a hypothesis, observed result, inference and proposed remediation. An evidence file's hash helps detect accidental changes relative to a trusted recorded digest; it does not establish who captured it, whether it is truthful, or whether a chain of custody exists.

## Finding template

| Field | Example (fictional) |
|---|---|
| ID and title | EDU-01, incorrect record visibility |
| Scope and build | Authorized staging build 1.0-test |
| Expected | Student A sees only A's seeded record |
| Observed | Dummy record B is visible to A in a controlled test |
| Evidence | Sanitized matrix E-001; UTC and role documented |
| Impact | Potential cross-account reading; no real records accessed |
| Confidence | Confirmed only for tested role and record type |
| Root cause | Server-side access check suspected; code review pending |
| Remediation | Enforce policy at endpoint/service layer |
| Retest | Verify A/B isolation and legitimate access; status pending |

Executive summary describes business consequences and coverage without jargon. Technical report includes reproducible minimal steps or sanitized evidence and conditions, limitations, risk rationale, remediation and owner. Never paste passwords, tokens, personal information or unrestricted successful attack artifacts into a public repository.

Retest using the same baseline probe and permitted cases, then check legitimate functionality. If the owner changes the building blocks, document build and scope differences. Mark fixed when observed evidence supports it, not merely because a patch ticket is closed. Preserve open findings and explicitly state what was not tested. Close engagement with agreed cleanup, evidence retention and accountable handover.

Reference: [OWASP WSTG v4.2 reporting](https://wstg.owasp.org/stable/5-Reporting/README/).
