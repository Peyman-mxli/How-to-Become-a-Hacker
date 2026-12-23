# Confidentiality and the evidence lifecycle

[Classroom](../README.md)

Define permitted data before a test. The NDA and data-handling plan should identify protected information, permitted uses, recipients, duration, exceptions, secure channels, storage, deletion and treatment of subcontractors. An NDA does not independently authorize access or override privacy obligations.

| Lifecycle stage | Control |
|---|---|
| Collection | Prefer synthetic or minimized evidence, avoid unrelated records |
| Transfer | Approved protected channel and intended recipient |
| Storage | Encryption, access control, segregation and audit |
| Reporting | Redaction, aggregation, reference IDs, approved recipients |
| Retention | Defined period, owner, legal holds and exceptions |
| Disposition | Approved method, verification and record |

Do not copy unnecessary sensitive records merely because they are accessible. Restrict any accidental exposure and escalate according to the agreed handling plan. Ordinary file deletion is not necessarily media sanitization; choose a method using media type, approved standards and data sensitivity. NIST SP 800-88 Rev. 2 is a program-oriented reference. Legal holds and contractual retention can prevent immediate destruction, so obtain responsible-owner approval for disposal. Never run destructive cleanup commands from a generic lesson.

**Example:** use EV-004 and a fabricated account identifier in a public learning report rather than a raw database row. Real client evidence remains in the approved private system, with access and retention controlled.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
