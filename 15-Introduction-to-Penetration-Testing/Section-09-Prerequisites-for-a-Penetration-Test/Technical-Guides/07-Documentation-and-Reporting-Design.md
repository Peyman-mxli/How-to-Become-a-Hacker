# Documentation and reporting design

[Classroom](../README.md)

Design the report before execution, so that evidence is useful and proportionate. Agree recipients, classification, submission channel, formats, severity methodology, deadlines, retest commitments and whether an urgent notification precedes the full report.

A log entry should identify UTC time, activity and asset IDs, authorized method category, input/configuration reference, observed result, constraints, evidence identifier and responsible analyst. Store private evidence separately and reference sanitized identifiers in reports. Hashes can help detect changes when compared to a trusted digest; they do not establish truth, ownership or time on their own.

| Report field | Example (fictional) |
|---|---|
| Finding | Missing server-side check in test environment |
| Evidence | EV-017 (private, synthetic) |
| Confidence | Confirmed in a controlled test |
| Impact | Possible unauthorized record access; scope-qualified |
| Recommendation | Enforce role and record ownership checks |
| Verification | Owner-approved negative and positive regression cases |

Separate candidate, confirmed, not tested, excluded and inconclusive cases. A blank result is not evidence of safety. Preserve the agreed audience distinction: executives need risk and decisions; engineers need reproducible, minimally sensitive technical details. Avoid exaggeration, and document gaps. Do not publish customer logs or actual academy solutions.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
