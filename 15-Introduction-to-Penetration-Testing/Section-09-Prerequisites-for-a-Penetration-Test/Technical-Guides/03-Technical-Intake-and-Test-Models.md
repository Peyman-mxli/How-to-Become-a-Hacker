# Technical intake and starting knowledge

[Classroom](../README.md)

Preparation depth reflects the agreed model, but authorization remains mandatory in every model. White-box testers receive detailed design and code; gray-box testers receive selected context and accounts; black-box testers start with little target knowledge. None means unlimited scope.

Build an intake checklist: asset ownership and environment, OS/build inventories, applications and dependencies, identity and trust boundaries, network diagrams, security monitoring, expected test identities, permitted test data and recovery contacts. Record source, freshness and confidence per item. A six-month-old architecture diagram is a hypothesis, not proof of current routing. Ask the client to reconcile drift.

| Artifact | Useful question | Limitation |
|---|---|---|
| Network diagram | Which trust boundaries are intended? | Actual policy may differ |
| Software inventory | Which components and versions need review? | Version alone is not proof of exploitability |
| Data classification | What must never enter test evidence? | Labels need verification with owner |
| Security controls | How will alerts be handled? | A declared control is not observed effectiveness |

Sensitive medical, industrial or backup systems demand specialist planning; exclude them unless specifically authorized with suitable safety arrangements. Passive research can still produce sensitive information; active reconnaissance requires the same scoping and time controls as any other direct interaction. For practice use only invented intake data, not live discovery.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
