# Penetration testing and professional reporting

[Lesson](../01-Infosec-Overview.md) | [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) | [OWASP](https://owasp.org/)

Security assessors identify network/application/infrastructure weaknesses, data exposure and misconfiguration, validate with minimum necessary evidence, assess business impact and recommend remediation. Permission is required before any assessment. Black box (limited starting knowledge), gray box (partial access), white box (extensive source/config knowledge) are knowledge models; phishing assessments and targeted red team scenarios describe different objectives/methods. No universal superiority.

Rules of engagement: client owner, exact assets and exclusions, time window/time zone, permitted techniques, prohibited actions, handling of credentials/data, rate limits, emergency stop, escalation contact, retention and reporting requirements. HTB labs authorize only assigned targets and permitted techniques. Public accessibility does not constitute consent.

Workflow: authorize -> gather scoped information -> assess -> validate minimally -> rate risk -> report -> retest. A vulnerability assessment can identify suspected issues; a penetration test validates agreed findings and impact; a red team scenario evaluates broader objectives and detection. Keep suspected/confirmed/fixed/accepted status distinct.

Report template: finding ID/title, date/scope, affected asset, prerequisite, observation, sanitized evidence and reproduction, expected/actual result, CIA impact, likelihood and business consequences, severity rationale, limitations, remediation, owner and retest. Example EDU-001: hypothetical missing record authorization in university API; confidentiality impact and loss of trust; enforce server-side ownership plus roles; retest with synthetic users A/B and confirm B cannot read A's record. No real vulnerability claimed.

If result is unclear, verify test accounts/permissions, scope, expected behavior, relevant logs and timestamps. Do not infer a finding from a tool alert alone. Preserve minimal redacted evidence; do not retain private student data. Avoid destructive or unnecessary actions. Retesting confirms specific controls, not universal security. Project application: verify UniTrack Flask role/record ownership and ProTrack-MX Supabase RLS using authorized staging and synthetic data. No execution or installation.
