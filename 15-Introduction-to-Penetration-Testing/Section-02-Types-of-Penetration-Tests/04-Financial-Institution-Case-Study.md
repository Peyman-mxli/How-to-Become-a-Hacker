# Financial institution: illustrative multi-perspective case

[Classroom](README.md)

The lesson describes a bank-like assessment without identifying a verified institution or providing evidence. Treat it as a teaching scenario. Its value is comparing the kinds of controls observed from different contexts, not reproducing compromises.

## Candidate findings and defensive validation

| Topic | Evidence to request | Corrective work |
|---|---|---|
| TLS certificate concern | Validity dates, approved hostname, certificate-chain result; separately note protocol version | Renew correctly, automate inventory and expiry alerts, verify deployment and trust |
| Input-to-database concern | Approved code review and safe dummy-data regression test | Bind inputs as values; minimize database privileges; verify error handling |
| Firewall rules | Approved intended access matrix vs sanitized configuration | Remove unjustified broad rules and confirm expected reachability |
| Password policy | Owner-approved policy, configuration and non-secret test case | Align password and authentication policy to risk and requirements; protect MFA/session controls |
| Unpatched software | Installed build, affected advisory, package backport status | Apply vendor remediation, validate and track exceptions |
| Wireless security | Approved wireless inventory, authentication and isolation configuration | Use appropriate authenticated access, segregate guest and corporate services |
| Human/physical | Fictional walkthrough observations and administrative policy | Strengthen controlled access and sensitive-material handling |

Avoid assuming certainty: outdated banners can be inaccurate; a TLS error need not expose data; a wireless network's mere existence is not proof of internal access; a firewall rule may be justified but needs documentation.

An assessment that reports several findings should tie each to a specific source, test context and minimum evidence. Improvements such as better segmentation, updates and training are appropriate recommendations. Outcomes must be verified using owner-authorized retests; the supplied case lacks raw evidence.

References: [OWASP TLS](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html), [OWASP SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet).
