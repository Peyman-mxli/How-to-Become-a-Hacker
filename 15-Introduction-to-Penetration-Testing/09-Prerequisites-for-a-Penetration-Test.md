# Section 9/21 — Prerequisites for a Penetration Test

[Module index](README.md) | [Expanded classroom](Section-09-Prerequisites-for-a-Penetration-Test/README.md)

## Learning goals

Prepare a defensible go/no-go decision before any security testing. Distinguish the commercial agreement, engagement scope, explicit authorization, operational rules and confidentiality. Define safe limits, assess technical readiness, agree escalation, confirm recovery arrangements, and plan evidence and reporting.

| Prerequisite | Expected artefact | Hold condition |
|---|---|---|
| Authorization | Signed, current permission from appropriate authority | Missing signature, expired terms, unclear ownership |
| Boundaries | Asset and method register, exclusions, precise time window | Unknown or out-of-scope asset or method |
| Technical context | Agreed intake and test model | Safety-critical dependency unresolved |
| Communication | Named primary/backup contacts and stop authority | Incidents cannot be escalated |
| Environment | Isolated workspace, logging, approved tooling | Unapproved network, tool or data handling |
| Recovery | Owner-confirmed backup and tested recovery evidence appropriate to risk | Required recovery evidence absent |
| Reporting | Deliverables, severity method, evidence plan | Recipients and evidence handling undefined |
| Liability | Contract and insurance review if applicable | Required coverage unresolved |
| Confidentiality | NDA and controlled evidence lifecycle | Sensitive data lacks protection/retention plan |

The MSA addresses the ongoing service relationship; the SoW is engagement-specific; the RoE captures conditions of execution. Authorization must come from a party entitled to grant it. An authorization letter can be part of or separate from operational rules; neither creates immunity. A black-box engagement may disclose less technical material, but cannot bypass permission. Explicit exclusions take precedence over broad scope wording. A tool license does not confer target access. Backups require recovery confidence appropriate to the planned risk; insurance requirements depend on contract and applicable law. Evidence retention must account for lawful holds.

## Assessment and practical status

No assessment question or mandatory lab appears in the supplied Section 9 page. Section XP and platform completion are not shown. This lesson uses original fictional examples only; no installation, live target, production project change, real testing, verified learner output or paid tool. Optional offline classroom work is in the expanded folder.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
