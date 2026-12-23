# Testing environment and tool readiness

[Classroom](../README.md)

Maintain a dedicated workspace with permitted network connections, isolated synthetic fixtures where possible, accurate time, restricted evidence storage and a known tool inventory. Segregate client data and personal projects; don't synchronize private logs to public Git.

Prepare versioned configuration, resource limits, approved source IPs, permissions and relevant licensing. Free and open-source tools can meet many training needs, but “free” is not a synonym for unconditional redistribution or commercial use. Review the license of the exact version and plugins. Download through trusted sources and check publisher-provided integrity information; freshness alone does not establish integrity.

| Readiness item | Verification |
|---|---|
| Clock | UTC timestamp and agreed timezone |
| Tools | Version and license record |
| Workspace | Permission review and client separation |
| Logging | Synthetic event recorded and readable |
| Connectivity | Owner-confirmed configuration; do not probe unapproved targets |
| Cleanup | Responsible owner, scope and evidence retention plan |

For Windows/WSL/Pwnbox, identify the actual execution host before selecting commands. A local isolated synthetic exercise needs no target network and no paid tool. Do not install tools or alter firewall/VPN settings just because the checklist exists. Execute only the assigned practice and record actual output.

## Free references

- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): planning and limitations; 2008 methodological publication.
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final): integrated preparation, response and recovery.
- [CISA/FBI/HHS advisory — resilience and restoration guidance](https://www.cisa.gov/sites/default/files/2023-07/aa22-294a-stopransomware-daixin-team.pdf): backup protection and restoration testing.
- [NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final): sanitization program and sensitive information.

These sources support methodological guidance, not a legal determination. Publication landing pages, the advisory search excerpt and current NIST response/sanitization source descriptions were consulted on December 23, 2026. Full SP 800-115 PDF retrieval was unavailable in this session. Contract and insurance examples are educational, not jurisdiction-specific advice.
