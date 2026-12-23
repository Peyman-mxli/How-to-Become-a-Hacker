# Communications, escalation and emergency stop

[Classroom](../README.md)

Before kickoff agree who monitors operations, who receives findings, who can stop work, and who may approve restart. Use designated authenticated channels; ensure primary and backup contacts are reachable during the agreed shift.

| Trigger | Immediate response | Resume condition |
|---|---|---|
| Unexpected service degradation | Stop the relevant activity; alert operations | Owner verifies stability and grants permission |
| Sensitive material appears unexpectedly | Stop collection, restrict access, notify data owner | Approved minimal handling plan |
| Critical weakness found without disruption | Report via approved urgent channel; avoid extra proof | Proceed only if existing permission and safety remain intact |
| Contact unreachable during incident | Remain stopped and follow backup escalation | Responsible authority reachable |

Keep a timeline: UTC time, event ID, symptoms, last activity, affected asset ID, decision, owner, acknowledgment and authorized follow-up. Avoid attributing impact to testing until evidence supports causation. Do not erase logs to conceal an incident. The client's response lead coordinates restoration; testers assist within their authority rather than improvising recovery. NIST SP 800-61 Rev. 3 places response preparation and recovery within ongoing risk management.

**Example:** at 18:20 UTC a staging application returns unexpected errors. Suspend test activity, tell the named contact, record what was observed, and wait. A service returning to normal is not by itself a resumption approval.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
