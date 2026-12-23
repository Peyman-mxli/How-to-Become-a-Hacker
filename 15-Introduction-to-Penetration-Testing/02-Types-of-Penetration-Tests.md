# Section 02 — Types of Penetration Tests

[Module index](README.md) | [Expanded classroom](Section-02-Types-of-Penetration-Tests/README.md) | [Previous section](01-Introduction.md)

## Objectives and prerequisites
Understand three starting-knowledge categories and two network perspectives; select a defensible combination based on risk and objectives; explain how information and access influence breadth, realism, cost and evidence; examine physical and human safeguards defensively; interpret the illustrative financial institution case without assuming it is an independently verified breach. Prerequisite: the authorization, rules of engagement and evidence concepts from Section 1.

## Two independent dimensions

Starting information answers: what is known or provided before the assessment? Network perspective answers: from which approved network vantage point are controls evaluated? A third, separate dimension is who has been told about the test. A fourth is asset category (application, infrastructure, physical controls, human process). None of these independently defines permission.

| Knowledge approach | Starting context | Useful focus | Limitation |
|---|---|---|---|
| Black-box | Few details about internal design, often only an approved target identity or interface | Observable behavior, unknown-network perspective | Time spent discovering context; hidden paths may remain untested |
| Gray-box (also grey-box) | Selected documentation, seeded low-privilege accounts or architecture subset | Role boundaries and contextual risks | Coverage depends on what was provided |
| White-box | Extensive approved design/access context, source, configuration and test accounts as applicable | Design, trust boundaries, code and root cause | Provided information can be stale; deployed behavior still needs verification |

A black-box test is not necessarily an internet test; a team could start from an approved internal test port with no architecture knowledge. White-box testing can include an external portal with source and deployment documentation. Full information does not grant unrestricted privilege. These are not guaranteed coverage percentages or official test-duration estimates.

![Eight-panel learning atlas](Section-02-Types-of-Penetration-Tests/Visual-Atlas.svg)

| Perspective | Point of observation | Question |
|---|---|---|
| External | Approved internet-facing boundary | Which public services enforce expected controls? |
| Internal | Approved inside-network position or equivalent internal access | Are segmentation, access control and trust boundaries effective with an existing foothold? |

| Combination | Fictional example |
|---|---|
| External + black-box | Public-facing demo portal, no source information |
| External + gray-box | Same demo portal, seeded customer account and limited API documentation |
| External + white-box | Same demo portal, owner-provided source/config, approved public-edge assessment |
| Internal + black-box | Isolated approved internal lab network, no inventory provided |
| Internal + gray-box | Lab workstation with a seeded employee account and group policy documentation |
| Internal + white-box | Internal design, sanitized firewall export and authorized configuration review |

## Financial institution case: separate evidence from inference

The supplied lesson illustrates combined testing with a bank-like environment; no organization, engagement record or raw evidence is supplied. Treat these as illustrative findings, not independently verified facts.

| Approach | Source example | Defensive interpretation |
|---|---|---|
| Black-box | Aging or invalid SSL certificate; suspected SQL injection | Check TLS certificate validity, trust, hostname and version separately; distinguish candidate input-handling defect from validated evidence; use parameter binding |
| White-box | Firewall policy, password policy, unpatched servers | Review intended vs approved actual policy, identity controls, package advisory applicability and change records |
| Gray-box | Insecure wireless environment and subsequent exposure | Assess wireless authentication and isolation design, authorized role boundaries and network segmentation |
| Human/physical assessment | Entry control concern and visible sensitive material | Verify visitor policy, supervision, reporting, clean desk/clear screen, secret handling and remediation with simulated data |

“SSL certificate” is a commonly used legacy name. Modern HTTPS uses TLS; a certificate expiration, hostname mismatch, trust failure and outdated protocol configuration are separate findings. An expired certificate alone does not demonstrate plaintext communication or unauthorized access. SQL injection risk arises when untrusted input changes the intent of a database query; parameterized statements keep values separate from SQL structure. Do not equate a screenshot or warning with actual breach evidence.

Tailgating means crossing an entry boundary without independent authorization alongside an authorized entrant. Responsible assessments of this issue use explicit physical-site permissions, pre-agreed observer/escort arrangements, emergency stop rules and minimal evidence; do not attempt real impersonation, entry or credential collection in this introductory section. Sensitive information seen during an approved walk-through must be handled under agreed data-minimization rules, not copied for practice.

## Choosing a test

Begin with an explicit question (public-edge exposure, role separation, configuration completeness, staff response). Choose knowledge, vantage point and approved technique independently. Scope sets targets, time, accounts, exclusions, third-party consent and safety. Use an agreed test matrix and coverage rationale; combination tests can cross-check reality and root cause but never guarantee exhaustive discovery.

If different phases are compared, separate what is learned in each phase from what was available initially. A team that receives source after a black-box phase cannot accurately describe later observation as independent of that source. Record information release, access, evidence, dates, build and limitations.

## Section status
One conceptual assessment question (+20 available question XP), no mandatory practical; section +10 available XP. Course answer handled privately and not reproduced here. Platform acceptance and earned XP unverified. Optional work uses fictional cases only.

## References
- [CREST, A Guide to Penetration Testing (2022)](https://www.crest-approved.org/wp-content/uploads/2023/04/A-Guide-to-Penetration-Testing-2022.pdf), knowledge-based test approaches.
- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final), sections 2.4 and 5.2, testing perspective and planning.
- [OWASP WSTG v4.2, Introduction](https://wstg.owasp.org/stable/2-Introduction/), application testing in development and release.
- [OWASP WSTG, admin interfaces](https://wstg.owasp.org/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/05-Enumerate_Infrastructure_and_Application_Admin_Interfaces/), role separation and review.
- [OWASP TLS cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html), transport security.
- [OWASP SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet), separation of SQL and data.
- [NIST SP 800-53 Rev. 5 physical access overlay](https://csrc.nist.gov/CSRC/media/Projects/risk-management/documents/overlayRepo/Electronic%20Physical%20Access%20Control%20Systems/ePACS%20Overlay_v1_SP800-53rev5-April2021.pdf).
- The course links [ENISA Threat Landscape 2024](https://www.enisa.europa.eu/publications/enisa-threat-landscape-2024); direct automated retrieval was blocked. No ENISA-specific statistics or conclusions asserted.
