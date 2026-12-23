# Section 08 — Structure of a Penetration Test

[Module index](README.md) | [Previous lesson](07-Penetration-Testing-vs-Vulnerability-Assessment.md) | [Expanded classroom](Section-08-Structure-of-a-Penetration-Test/README.md)

## Learning goals and prerequisites

Review the authorization, ethics, assessment types, scope and VA/PT distinction covered in Sections 1–7. Explain nine lifecycle activities, distinguish their objectives, connect evidence to remediation, recognize permission gates, and identify when activities overlap, repeat or must be omitted. All original exercises are offline tabletop cases; no live scan, staff contact, credential operations, privilege changes or production tests.

![Nine-stage lifecycle atlas](Section-08-Structure-of-a-Penetration-Test/Visuals/lifecycle.svg)

## Lifecycle at a glance

| Phase | Purpose | Example deliverable |
|---|---|---|
| Pre-engagement | Confirm legitimate authority, risk and scope | Signed scope and rules of engagement |
| Information gathering | Build reliable context for approved assets | Source-labeled asset inventory |
| Vulnerability assessment | Evaluate candidate weakness and applicability | Triage matrix and evidence gaps |
| Exploitation | Establish a bounded policy violation where authorized | Minimal proof and limitations |
| Post-exploitation | Assess potential impact of a permitted initial access condition | Bounded impact and control matrix |
| Lateral movement | Evaluate authorized cross-system trust boundaries | Segmentation and access-policy evidence |
| Proof of concept | Make a finding verifiable and safely reproducible | Sanitized expected/observed test record |
| Post-engagement | Communicate findings, limitations and recommendations | Executive and technical reports, cleanup record |
| Remediation support/retesting | Help correct findings and verify specific outcomes | Owner actions and independent retest status |

This nine-part instructional model is not a universal sequence or nine required permissions. NIST organizes assessment activities into broader phases. Information gathering and analysis may recur, proof is collected during testing rather than postponed, and reporting/urgent communication occur throughout. Post-exploitation and lateral movement can overlap; high-risk actions are excluded unless separately authorized and necessary. Stop or escalate unexpected impacts. A written approval cannot be inferred from a discovered dependency.

## 1 — Pre-engagement

Agree purpose, scope, target owners, test identities, dates/time zone, allowed methods, exclusions, evidence limits, monitoring, contacts, stop rules and change/cleanup process. RoE translates scope into operational conditions. An NDA protects disclosure, not testing authority; a service contract/SOW describes agreed work. Confirm third-party rights and resource owner approval. Written authorization is required before active testing.

## 2 — Information gathering

Passive information gathering uses available records or authorized supplied material without direct testing of target infrastructure. It may still create logs with search providers or other services, expose researcher queries or process sensitive information; it is not guaranteed anonymous or risk-free. Active reconnaissance directly interacts with assets: host discovery, port/service identification and banners. Nmap is a network inventory/security tool; host discovery may miss filtered or inactive devices. No open port proves a vulnerability.

The source demonstration references private range 172.16.7.0/24: 256 address values, from .0 through .255; normally .0 network and .255 broadcast in the conventional subnet model. A private address can belong to a different organization, VPN or network. Do not scan the range merely because it is in RFC 1918 space. Optional classroom work only expands a documentation prefix offline using Python, without sending probes.

## 3 — Vulnerability assessment

Correlate candidate findings with approved asset evidence, software vendor information and configuration. Distinguish missing visibility, false positives, untested conditions and confirmed weaknesses. Analyze relationships conceptually only within scope; multiple observations may share a root cause. Prioritize based on contextual impact/confidence, not scanner labels alone.

## 4 — Controlled validation (exploitation)

Demonstrate the minimum security-policy failure allowed by the RoE, ideally with dedicated test accounts and synthetic records. Confirm the preconditions and stop when sufficient evidence is available. Document expected versus observed behavior, actual test context and limits. Do not escalate from a validation finding into a new activity without authorization or claim an actual breach solely from a hypothetical consequence.

## 5 — Post-exploitation

Consider what a validated access position would imply for the approved controls and business process. Privilege escalation concerns gaining additional permissions; persistence concerns durable access; collection/exfiltration concerns data retrieval or transfer; lateral movement concerns crossing systems. These are distinct adversary objectives; they are not default testing requirements. Appropriate evidence may be a tabletop analysis, a configuration review or explicitly bounded owner-approved simulation using dummy data. Real credentials, actual sensitive data transfer, durable access and arbitrary changes are outside this classroom.

## 6 — Lateral movement

Assess trust relationships and segmentation. Distinguish network reachability, identity authentication and resource authorization: a permitted network connection does not grant a role or permission. Shared credential risks and pass-the-hash (abuse of reusable authentication material in certain contexts) are threats; study defenses such as credential isolation, least privilege, appropriate authentication protections, segmentation and monitoring. Do not acquire or reuse credential material or attempt cross-system access in this exercise. Build a fictional approved flow matrix and compare expected controls with supplied benign outcomes.

## 7 — Proof of concept

A PoC is enough verifiable evidence to support the specific claim. Record test ID, scope, build, preconditions, expected/observed outcome, evidence reference, test-account role and confidence. Describe safe reproduction for authorized recipients and preserve sensitive artifacts privately. A repeatable report with dummy data is better than aggressive demonstration. No unrestricted exploit code or protected training material in this public portfolio.

## 8 — Post-engagement

Summarize the most significant risks and limitations in plain language for executives; provide technical findings with evidence, affected assets, contextual severity, correction, owner and retest criteria. Use approved protected report delivery, disclose untested areas, revoke temporary access as agreed, return or properly dispose of evidence according to retention policy, and coordinate owner-approved cleanup. Do not remove logs that must be retained.

## 9 — Remediation support and retesting

Clarify root causes, agree owners and deadlines and help evaluate corrective designs. A developer's implementation record is not independent verification. Retest the original issue and permitted related regression cases; compare build, role, expected behavior and observed outcome. Mark pass, fail, pending, blocked or excluded as appropriate. A passing retest is evidence about that scope and time, not proof that no new issues exist.

## Fictional project application

A mock school portal inspired by UniTrack and ProTrack-MX permits teacher A to see only its assigned class. The assessment plan includes only the isolated demo, not real deployments or school records. Supplied invented evidence shows one denied policy outcome incorrectly allowed. Report the policy discrepancy, correct the server-side ownership check, retest expected permitted and denied behaviors, and document limitations. No real project change or vulnerability is asserted.

## References

- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) (2008): planning, technical assessment, analysis and mitigation; methodological foundation, not a modern tool manual.
- [Nmap reference guide](https://nmap.org/book/man.html), [target specification](https://nmap.org/book/man-target-specification.html), [host discovery](https://nmap.org/book/man-host-discovery.html): interpret CIDR, list discovery and active probes; authorization remains independent.
- [RFC 1918](https://www.rfc-editor.org/info/rfc1918/): private address allocations; no grant of testing permission.
- [MITRE ATT&CK Enterprise tactics](https://attack.mitre.org/tactics/): adversary objectives, not a mandatory pentest sequence.
- [OWASP WSTG v4.2 reporting](https://wstg.owasp.org/v42/5-Reporting/): audience, findings, protected delivery and remediation.
- [HTB Penetration Testing Process module](https://academy.hackthebox.com/module/details/90): related study module cited in source lesson. Full free access not verified; no purchase required or recommended for this section.

## Actual section status

No Academy assessment questions or required practical supplied; section XP not visible. No live test, install, purchase, credential access, data extraction or real system modification. Documentation completion is distinct from HTB completion and rewards.
