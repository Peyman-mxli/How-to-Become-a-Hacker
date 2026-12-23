# Section 01 — Introduction to Penetration Testing

[Module index](README.md) | [Expanded classroom](Section-01-Introduction/README.md)

## Learning objectives

Explain why authorization and scope precede technical testing; distinguish scanning from validation; trace the assessment lifecycle; translate a finding into business risk; describe the ten important objectives; understand what a point-in-time assessment can and cannot establish.

No prior offensive experience is needed. Familiarity with networks, HTTP, authorization and system administration from previous modules is useful. This is independent educational material, not a reproduction of the course.

## What a pentest establishes

A penetration test is an authorized, time-bounded examination of a defined system using realistic adversarial assumptions to validate weaknesses and determine their consequences. A scanner may identify a possible issue, but a tester must interpret the evidence, consider false positives and demonstrate the smallest safe proof permitted by the engagement. Being technically capable of accessing something never grants permission. Obtain written authorization from the responsible owner, confirm third-party dependencies, and stop if scope is uncertain.

A login control can work perfectly while object-level authorization fails. An isolated school application with fictional accounts, for example, might show account A's grades to account B. Test the intended policy using dummy records, stop after confirming the relevant boundary, and recommend server-side ownership/role checks. This is a hypothetical example, not a claim about any actual UniTrack deployment.

## Assessment types

| Method | Typical output | Limitation |
|---|---|---|
| Configuration review | Deviations from an approved baseline | Does not always establish an attack path |
| Vulnerability assessment | Suspected and verified weaknesses, affected assets | Scanner results can be stale, false positive or incomplete |
| Penetration test | Controlled validation, business consequence and corrective recommendations | Scope, time, access and safety limit coverage |
| Red-team exercise | Evidence about detection and response to agreed objectives | Different purpose; not an exhaustive vulnerability inventory |

Combine methods. Manual source review can identify business-logic problems a scanner overlooks; social engineering is a separate sensitive activity requiring explicit permission and safeguards, never a default extension of an engagement.

## Lifecycle

![Original eight-panel assessment atlas](Section-01-Introduction/Visual-Atlas.svg)

| Phase | Question | Deliverable |
|---|---|---|
| Pre-engagement | What is authorized? | Signed scope, contacts, stop criteria |
| Information gathering | What is in scope and how does it work? | Asset and service inventory, hypotheses |
| Vulnerability assessment | Which weaknesses merit validation? | Candidate findings, evidence and uncertainty |
| Exploitation | Does the suspected weakness actually violate an intended policy? | Minimum safe validation evidence |
| Post-exploitation | What impact can legitimately be established? | Bounded impact assessment |
| Lateral movement | Would trust relationships widen impact, and is testing them permitted? | Approved trust-boundary analysis |
| Proof of concept | Can the owner reproduce the finding safely? | Sanitized proof and expected-versus-observed behavior |
| Post-engagement | How should the organization reduce and verify risk? | Findings, remediation, retest, cleanup |

These are logical activities, not compulsory linear steps. An engagement may disallow later phases; the tester can revisit discovery after new evidence appears. NIST uses broader planning, execution and post-execution categories and a penetration-testing methodology; OWASP WSTG organizes web testing into relevant domains. Framework names and phase counts differ.

## Ten objectives and evidence

| Objective | Evidence to seek |
|---|---|
| Identify weaknesses | Configuration or controlled test evidence |
| Validate controls | Expected versus observed policy enforcement |
| Detection and response | Agreed event, alert, analyst response and timestamps |
| Real-world impact | Affected confidentiality, integrity, availability and business process |
| Prioritize remediation | Contextual severity, owner, deadline, dependencies |
| Compliance and due diligence | Traceability to applicable requirements; not an automatic compliance certificate |
| Security awareness | Lessons for developers, operators and management |
| Patch verification | Inventory, applicable version or safe retest, regression evidence |
| New technology assurance | Pre-release test matrix and deployment constraints |
| Baseline improvement | Comparable scope, methods, coverage and retest status over time |

## Case context: MOVEit Transfer (2023)

The CISA/FBI joint advisory describes exploitation of a SQL injection zero-day (CVE-2023-34362) in a managed file transfer product. The defensive lesson is to reduce exposed attack surface, inventory dependencies, monitor suspicious file-transfer behavior, apply vendor remediation and run controlled validation. A prior test might have found the flaw if the affected functionality was included and the conditions were recognized; there is no evidence here that a test would necessarily have prevented the incident. Secure development, monitoring, patch response and threat intelligence are complementary.

## Limitations

A result reflects the exact assets, test account roles, build, dates and allowed techniques. A clean report is not proof of absence. Repeat after meaningful changes and at a cadence based on risk and applicable obligations. Do not equate a CVSS score with business risk or a successful patch installation with absence of regression. Never retain unnecessary sensitive information.

## Section checkpoint

The supplied Section 1/21 has no assessment questions and no mandatory practical. It displays 10 available section XP. Documentation does not prove HTB completion or XP earned. All worked examples use fictional data; no external test was executed.

## References
- [NIST SP 800-115, Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final), published 2008; use as a methodological foundation rather than a current tool manual.
- [OWASP Developer Guide: Web Security Testing Guide](https://devguide.owasp.org/en/06-verification/01-guides/01-wstg/); select tests relevant to the system.
- [OWASP WSTG v4.2: Reporting](https://wstg.owasp.org/stable/5-Reporting/README/).
- [FIRST CVSS v4.0 specification](https://www.first.org/cvss/v4.0/specification-document).
- [CISA/FBI advisory AA23-158A on MOVEit](https://www.cisa.gov/sites/default/files/2023-06/aa23-158a-stopransomware-cl0p-ransomware-gang-exploits-moveit-vulnerability.pdf).
- [PCI SSC: significant change FAQ](https://www.pcisecuritystandards.org/faqs/1317/). Confirm the applicable current PCI DSS version and scope before asserting a particular obligation.
