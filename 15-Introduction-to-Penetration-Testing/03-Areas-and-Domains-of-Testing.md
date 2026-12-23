# Section 03 — Areas and Domains of Testing

[Module index](README.md) | [Expanded classroom](Section-03-Areas-and-Domains-of-Testing/README.md) | [Previous section](02-Types-of-Penetration-Tests.md)

## Learning objectives and prerequisites
Understand seven technology- and environment-oriented specializations, identify appropriate control questions and evidence, separate the domain from the knowledge level and testing perspective, and design a coordinated assessment with safe cross-domain handoffs. Review IP/networking, HTTP, identity, rules of engagement and Section 2's independent dimensions. No particular certification, paid tool, or live environment is necessary for this lesson.

A domain describes what is assessed, whereas a knowledge model describes context supplied to testers and a vantage defines their starting position. One engagement may span multiple domains or deliberately constrain coverage. A network specialist benefits from understanding web and identity; a web specialist needs transport and network fundamentals. The appropriate focus depends on assets, business risks, approved scope and skill, not a universal ranking.

![Original eight-panel atlas](Section-03-Areas-and-Domains-of-Testing/Visual-Atlas.svg)

| Domain | Examples of assets | Control question | Free learning tools (subject to scope) |
|---|---|---|---|
| Network infrastructure | Routers, switches, firewalls, servers | Which services and flows should be reachable and why? | Wireshark, tcpdump, Nmap in approved labs |
| Web application | UI, backend, API, integration | Are identity, resource authorization, input handling and sessions correctly enforced? | Browser developer tools, curl, OWASP ZAP |
| Mobile application | Android/iOS client, storage, runtime, backend | Are secrets protected, communication authenticated and privileges minimal? | Android Studio emulator, JADX and MobSF on owned lab artifacts |
| Cloud infrastructure | VM, managed storage, IAM, network, container | Are resource policies, isolation, secrets and ownership correct? | Local mock policies and configuration reviews |
| Human and physical | Visitor/entry system, staff process, monitoring | Are independent authorization, awareness and reporting effective? | Tabletop and fictional process review |
| Wireless | AP, clients, corporate and guest networks | Are authentication, encryption and isolation appropriate? | Sanitized inventory, Wireshark for approved supplied captures |
| Software | Source, executable, OS and firmware | Does implementation preserve invariants and handle unexpected inputs safely? | Python unittest, Ghidra, GDB, Bandit on local examples |

Listing a tool is not permission to use it on any target. Free community tools may have separately licensed extensions, paid management services or platform prerequisites; the optional classroom uses only standard-library Python and a local browser.

## Network infrastructure
Network assessment examines segmentation and service exposure alongside configuration, authentication, update status and protocol evidence. Port scanning is active discovery and service enumeration identifies candidate service details; neither alone proves a vulnerability. Review firmware and patch applicability with owner-approved inventory. A firewall may permit one flow but identity and application policy remain separate. Network understanding supports other domains, but not every test requires active scanning.

## Web application
A browser communicates with backend services. Client-side checks and hidden controls are not substitutes for server-side authorization. Consider SQL injection (data influencing query syntax), XSS (untrusted content interpreted as executable script), broken authentication (identity assurance failures), insecure object access (missing per-resource authorization), session lifecycle, sensitive data and API/integration boundaries. External integrations require separate authorization. Use secure input handling, parameter binding, contextual output encoding, server-side access checks and least privilege; verify with fictional cases.

## Mobile application
The device runtime is a distinct trust boundary. Assess local storage, cryptography, platform interaction, application authentication, authorized network communication and code quality on dedicated devices/emulators. Android and iOS have different sandbox and secure-storage facilities. Certificate validation and encrypted transport are distinct from backend authorization. Mobile controls cannot replace server-side enforcement. OWASP MASVS / MASTG organize mobile requirements and tests.

## Cloud infrastructure
Cloud resources are configuration-driven. Assess identity and access management, storage access policy, network restrictions, resource isolation, workload/container configuration and logging. IaaS, PaaS and SaaS responsibilities vary by provider and service: the provider protects its underlying infrastructure, while customers must configure authorized resources and protect their data and identities as applicable. Never assume tenant ownership allows assessment of another tenant, shared provider infrastructure or every service.

## Human and physical controls
Evaluate agreed awareness training, visitor authorization, badges, monitoring, document handling, workforce reporting and approved response processes. Phishing and pretexting are forms of manipulation; study them at a defensive conceptual level, not by performing deception against real staff. Only explicit site-specific and activity-specific approval permits a physical or staff exercise. Use tabletop cards, non-sensitive simulated outcomes, an approved observer and stop rules. Do not collect real credentials or enter restricted facilities.

## Wireless
Wireless uses radio communication. Assess authorized access points and devices through configuration, encryption/authentication, approved monitoring, coverage and separation between guest/corporate/wired systems. An authenticated user is not automatically authorized for internal services. Rogue access-point candidates require ownership/context verification. Do not intercept neighboring networks, interfere with connectivity or collect real traffic for this lesson.

## Software
Static analysis inspects code or compiled artifacts without execution; dynamic analysis observes a running program in a controlled setting. Reverse engineering investigates program structure with appropriate rights, and fuzzing exercises code with varied inputs to reveal robustness defects. A crash indicates abnormal behavior, not automatically exploitability; memory leaks consume resources and are distinct from disclosure. Review input validation, bounds, memory lifetime, errors and dependency integrity in an isolated test workspace.

## Cross-domain assessment
A fictional education service has a browser and mobile app, an API, managed cloud storage, school Wi-Fi and administration processes. Each layer has independent controls, but a single issue can span domains: an API object policy defect is visible to both clients, while a storage policy issue may be cloud-specific. Correlate observations and consolidate shared root causes; preserve affected contexts, untested dependencies and residual uncertainty. Never extend the scope automatically upon discovering a dependency.

Career specialization follows interest and depth: network foundations, web/API, mobile, cloud security, software assurance, wireless or human/physical assessment. Collaborative tests combine specialists with written handoffs, not a limitless all-domain test. For the learner's full-stack and educational-project background, web/API and secure software are useful complementary directions after network fundamentals.

## Section checkpoint
One conceptual question (+20 available question XP); +10 available section XP. No mandatory lab. Private answer candidate supplied and independently corroborated; not reproduced publicly as an assessment answer. HTB acceptance and earned XP unverified.

## Primary references
- [NIST SP 800-115, technical security testing and assessment](https://csrc.nist.gov/pubs/sp/800/115/final) (2008, methodological foundation).
- [CREST guide to penetration testing](https://www.crest-approved.org/wp-content/uploads/2023/04/A-Guide-to-Penetration-Testing-2022.pdf) (2022).
- [OWASP Web Security Testing Guide](https://wstg.owasp.org/) and [API object-level authorization](https://wstg.owasp.org/latest/16-API_Testing/02-Broken_Object_Level_Authorization/) (latest branch can change).
- [OWASP Mobile Application Security Verification Standard](https://mas.owasp.org/MASVS/02-Frontispiece/) and [mobile testing guidance](https://mas.owasp.org/).
- [AWS IAM security and shared responsibility](https://docs.aws.amazon.com/IAM/latest/UserGuide/security.html), [Azure responsibility model](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [Google Cloud responsibility and shared fate](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate).
- [NIST SP 800-53 Rev. 5 electronic physical access overlay](https://csrc.nist.gov/CSRC/media/Projects/risk-management/documents/overlayRepo/Electronic%20Physical%20Access%20Control%20Systems/ePACS%20Overlay_v1_SP800-53rev5-April2021.pdf).
- [NIST SP 800-153 WLAN security](https://csrc.nist.gov/pubs/sp/800/153/final) (2012; modern wireless mechanisms need current vendor/standards guidance).
- [NIST SP 800-218 SSDF v1.1](https://csrc.nist.gov/Pubs/sp/800/218/Final) (2022).
