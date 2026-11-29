# 01 — Infosec Overview

Source: learner-supplied HTB Getting Started Section 1/23; independent explanations and supplemental professional examples. Reward displayed: +10, not yet confirmed earned. No mandatory question, lab, or installation. Examples below are illustrative, not observed test results. Work only within written authorization or the assigned HTB lab.

![Original framed visual atlas](Assets/01-Infosec-Overview.svg)

[Download and open the offline CIA simulator and interactive risk matrix](Assets/01-Infosec-Interactive.html). GitHub's Markdown renderer does not execute JavaScript; download the HTML and open locally in a browser. No network calls or dependencies. The atlas reproduces the educational concepts in chat, not exact UI exports.

## 1. Information security

Information security (InfoSec) protects information and the systems that store, process and transmit it against unauthorized access/disclosure, alteration, destruction, loss, misuse and disruption. It reduces incident impact and supports reputation and business continuity. Information may be electronic (database), physical/tangible (printed examination or design blueprint), or intangible (knowledge and intellectual property). Cybersecurity primarily protects digital systems and information; protecting a paper exam is InfoSec, while protecting a database of results is both. Security is broader than hacking and includes governance, people, processes and technology.

| Specialization | Responsibility | Example technologies |
| --- | --- | --- |
| Network and infrastructure security | Protect networks, servers and communication; segmentation and secure configurations | Firewalls, VPNs, Wireshark |
| Application security | Prevent and detect software flaws across the SDLC | OWASP ZAP, Burp Suite Community |
| Security testing | Evaluate safeguards under authorization | Nmap, testing frameworks |
| Systems auditing | Evaluate controls, configuration and compliance | Lynis, audit logs |
| Business continuity planning | Keep essential operations functioning during disruption | Backups, failover |
| Digital forensics | Preserve, collect and analyze digital evidence | Autopsy, Volatility |
| Incident detection and response | Detect, investigate, contain and recover | Wazuh, SIEM |

These tools are examples, not installation requirements. Information assurance supports confidentiality, integrity and availability even through natural disasters, malfunction and security incidents. Absolute prevention is impossible; resilient controls limit impact and enable recovery.

## 2. CIA triad

NIST FIPS 199 categorizes information systems using confidentiality, integrity and availability objectives.

- Confidentiality: restrict access to authorized people, apps or systems. A student views only their own record; administrators see records permitted by their duties; outsiders cannot read private records. Controls: encryption, authentication, MFA, RBAC (role-based access control), least privilege and HTTPS. Authentication proves identity; authorization determines allowed actions; TLS protects transport, not server-side access decisions.
- Integrity: maintain accuracy/completeness and prevent unauthorized changes. A grade of 85 must not be changed to 100 by a student. Controls: trusted hashes, message authentication codes, digital signatures, DB constraints, server-side authorization and protected audit logs. A hash can detect change against a trusted reference but cannot authenticate origin alone; HMAC uses a secret and a signature uses a private key with public verification.
- Availability: authorized users can obtain information/services when needed. Encrypted data is not useful when inaccessible. Controls: tested backups, redundancy, load balancing, recovery, capacity planning, DoS protection. Backup existence is not evidence that restoration works.

| Incident | Primary objective affected |
| --- | --- |
| Unauthorized database disclosure | Confidentiality |
| Unauthorized grade modification | Integrity |
| Server hardware failure | Availability |
| Theft of private documents | Confidentiality |
| Financial record manipulation | Integrity |
| Network outage | Availability |
| Ransomware | Integrity and availability; potentially confidentiality if data was accessed/stolen |

### Interactive CIA incident model

| Scenario | C | I | A | Explanation and controls |
| --- | --- | --- | --- | --- |
| Student records disclosed | Compromised | Not shown affected | Not shown affected | Unauthorized people read records; server-side authorization, least privilege, protected storage |
| Grades altered without permission | Not shown affected | Compromised | Not shown affected | Data was changed; role permissions, database validation, protected audit trails |
| University server unavailable | Not shown affected | Not shown affected | Compromised | Authorized users cannot reach service; monitoring, tested backups, redundancy and recovery |
| Ransomware encrypts database | Not shown affected / investigate | Compromised | Compromised | Confidentiality may also be affected; isolate, investigate, contain and restore trusted backups |

The offline simulator has these four selectable states. Not shown affected is not evidence of safety. Investigate every objective.

## 3. Integrity demonstration (local disposable files)

Use an empty disposable directory to avoid overwriting existing files. Optional educational example, not an HTB exercise; no execution claimed.

PowerShell on Windows 11:

```powershell
Set-Content -Path .\integrity-demo.txt -Value "Grade: 85"
$original = (Get-FileHash -Path .\integrity-demo.txt -Algorithm SHA256).Hash
Set-Content -Path .\integrity-demo.txt -Value "Grade: 100"
$modified = (Get-FileHash -Path .\integrity-demo.txt -Algorithm SHA256).Hash
$original -eq $modified
```

Expected output: `False`. Set-Content writes/replaces content; -Path selects the file; -Value supplies content; Get-FileHash computes a digest; -Algorithm SHA256 selects SHA-256; .Hash extracts the digest; $original and $modified retain the two fingerprints; -eq tests equality.

Ubuntu WSL2:

```bash
printf 'Grade: 85\n' > integrity-demo.txt
sha256sum integrity-demo.txt > integrity-demo.sha256
printf 'Grade: 100\n' > integrity-demo.txt
sha256sum -c integrity-demo.sha256
```

Expected output includes `integrity-demo.txt: FAILED` (and potentially a warning). printf writes the supplied text and newline; > redirects and overwrites a local file; sha256sum creates a SHA-256 digest and file name; -c checks the recorded digest against the current file. A mismatch indicates bytes differ, not who altered them. Different line endings/encodings can produce different hashes; compare consistent bytes. Protect the trusted baseline from unauthorized edits. No new software needed.

## 4. Risk management

Organizations should balance protection, usability, costs and productivity. Disconnecting a university from the internet may reduce some exposure but block essential services. Information assurance is also relevant to natural disasters and equipment failures.

| Term | Meaning and example |
| --- | --- |
| Asset | Valuable resource, e.g. student database |
| Threat | Potential cause of harm, e.g. unauthorized user |
| Vulnerability | Weakness, e.g. missing access control |
| Likelihood | Estimated chance of harmful event |
| Impact | Consequences, e.g. disclosure of records |
| Risk | Potential harm from uncertainty, e.g. unauthorized disclosure |
| Control | Measure managing risk, e.g. server authorization |
| Residual risk | Risk remaining after controls, e.g. future authorization defect |

A threat may exploit a vulnerability affecting an asset, producing business consequences. Threats can also be accidental or environmental.

### Five-step HTB model

1. Identify: inventory assets, dependencies and weaknesses; include legal, environmental, market, regulatory and operational risks.
2. Analyze: determine likelihood and impact; map risk to policies, procedures, business processes and existing controls.
3. Evaluate: rank and prioritize, deciding acceptance, avoidance, mitigation or transfer against risk tolerance.
4. Deal with risk: implement treatment with system owners, stakeholders, developers and administrators.
5. Monitor: verify controls, review risks continuously and reassess after changes, incidents or vulnerabilities. Scores may change from low to medium/high. Feed lessons into identification.

NIST SP 800-30 Rev. 1 supplies additional formal risk assessment guidance, not an identical five-step model.

### Risk matrix

Illustrative ordinal score = likelihood × impact, each 1–5. Likelihood rows, impact columns:

| L / I | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5 | 5 | 10 | 15 | 20 | 25 |
| 4 | 4 | 8 | 12 | 16 | 20 |
| 3 | 3 | 6 | 9 | 12 | 15 |
| 2 | 2 | 4 | 6 | 8 | 10 |
| 1 | 1 | 2 | 3 | 4 | 5 |

1–5 Low (monitor and consider approved acceptance), 6–11 Medium (plan proportionate controls), 12–19 High (prioritize treatment with owner), 20–25 Critical (escalate promptly). These are illustrative thresholds, not NIST requirements, probabilities, dollar estimates or CVSS. A numerical rank supports judgment, not substitutes for it. Default interactive example L=4, I=5, score=20 Critical; reducing L to 2 with I=5 gives 10 Medium residual risk. The offline sliders update both matrix selection and interpretation.

### Treatment strategies

| Strategy | Meaning | Example |
| --- | --- | --- |
| Accept | Informed approved retention within tolerance; monitor | Low impact cosmetic defect |
| Avoid | Stop/redesign risk-generating activity | Remove unnecessary public endpoint |
| Mitigate/control | Reduce likelihood or impact with safeguards | Enforce authorization, test backups |
| Transfer/share | Shift some financial consequences via insurance/contract | Cyber insurance |

Transfer does not automatically eliminate security/legal responsibility. Acceptance does not mean ignore; assign an owner, review date and escalation conditions.

### Original university risk register

| Risk | L | I | Score | Treatment |
| --- | ---: | ---: | ---: | --- |
| Unauthorized record access | 4 | 5 | 20 | Mitigate |
| Database outage | 3 | 5 | 15 | Mitigate |
| Unnecessary public endpoint | 4 | 4 | 16 | Avoid |
| Financial loss | 3 | 4 | 12 | Transfer part |
| Minor cosmetic UI defect | 2 | 1 | 2 | Accept |

If stronger authorization reduces likelihood of the first risk from 4 to 2, impact still 5, residual score becomes 10. Illustrative assumptions, not live findings. Document owner, controls, treatment deadline, evidence, residual score and monitoring frequency.

## 5. Red, Blue and Purple teams

Red team simulates adversarial behavior under written scope: penetration testing, controlled social engineering, adversary emulation, control validation and reporting. Blue team strengthens defenses, analyzes risk, maintains policies, patches systems, monitors, detects, investigates, contains and recovers from threats. The supplied lesson describes defensive roles as a large part of the field; no labor-market percentage asserted.

| Characteristic | Red | Blue |
| --- | --- | --- |
| Approach | Offensive simulation | Defensive protection |
| Goal | Demonstrate weaknesses/control gaps | Prevent, detect and respond |
| Activity | Authorized assessment | Continuous monitoring |
| Tools (examples) | Nmap, Burp Suite, OWASP ZAP | Wazuh, Suricata, Wireshark |
| Deliverables | Findings, simulation report | Alerts, incident reports, improved controls |
| Shared objective | Reduce organizational risk | Reduce organizational risk |

Purple teaming (supplemental) is collaboration: share evidence of a detection gap, improve monitoring and repeat controlled test. Not necessarily a permanent team. Penetration testing evaluates weaknesses in scope; red teaming is often objective-driven realistic simulation emphasizing detection and response. Related, not interchangeable. Neither means unlimited permission.

## 6. Penetration tester role

Identify external/internal risks: unnecessary exposed network services, broken web authorization, infrastructure misconfiguration, weak authentication, sensitive-data exposure, missing business approval procedures, monitoring gaps and reputational harm. Validate responsibly, communicate reproducible evidence, explain risk and recommend remediation. Understand business context, assets and controls before rating findings; technical severity does not equal organizational risk.

### Original expanded lifecycle

1. Authorization and scope: written permission and boundaries.
2. Information gathering: understand authorized environment.
3. Assessment: identify and analyze possible weaknesses.
4. Controlled validation: collect minimum necessary evidence.
5. Risk analysis: evaluate severity and business impact.
6. Reporting: explain findings and corrective controls.
7. Retesting: confirm fixes, record remaining risks.

NIST SP 800-115 is a supporting technical reference; this is an original pedagogical sequence. Scope must specify systems, dates, allowed/prohibited methods, sensitive-data handling, emergency contacts, stop conditions and reporting expectations. Public accessibility is not consent.

### Assessment types

Black box: limited internal information; gray box: partial information/agreed access; white box: extensive information (source, architecture), often broad in-scope coverage. These starting-knowledge levels differ from assessment techniques or objectives. Phishing assessment: authorized controlled social engineering simulation to evaluate awareness and controls. Targeted red team: objective-driven simulation of an agreed real-world threat scenario. These categories can overlap. Do not test outside scope.

## 7. Professional reporting

| Field | Hypothetical example |
| --- | --- |
| Finding ID | EDU-001 |
| Title | Missing record-level authorization |
| Asset | University student records API |
| Status | Hypothetical, not observed |
| Description | Missing ownership check could permit unauthorized record access |
| Security impact | Confidentiality |
| Business impact | Disclosure and loss of trust |
| Remediation | Enforce server-side record ownership and role permissions |
| Retest | Verify separate authorized test users cannot access each other's records |

Actual findings need scoped reproduction, minimal sanitized evidence, limitations, severity rationale, owner, corrective guidance and retesting. Consider exposure, exploitability, asset sensitivity, controls and business impact.

## 8. Applying principles to projects

Conceptual only; no live project audit performed. UniTrack Flask: authorized user -> HTTPS -> Flask authentication/RBAC -> confidentiality (permissions/encryption), integrity (validation/audit records), availability (monitoring/recovery) -> protected student/access database. Confidentiality: roles, protected records, secure sessions. Integrity: correct entrance/exit records, validation, logs. Availability: backups, monitoring and recovery.

ProTrack-MX React/Supabase: confidentiality via row-level security, private messages and protected storage; integrity via authorized grade/attendance updates and DB constraints; availability via reliable services, recovery and error handling. Verify controls using separate authorized test accounts and non-production data; feature existence does not prove effectiveness.

## 9. Additional framework: NIST CSF 2.0

Six continuous and interconnected functions: Govern (policy, accountability, risk strategy); Identify (assets, threats, risks); Protect (safeguards); Detect (discover incidents); Respond (manage and contain); Recover (restore services/operations). The atlas is an original conceptual illustration, not an official NIST diagram.

## 10. Module direction and checkpoint

Upcoming topics from the learner's supplied introduction: pentest distro selection/navigation, common technologies and essential tools, testing levels and basics, first authorized HTB machine, obtaining help, pitfalls, platform navigation. Skills transfer beyond deliberately vulnerable labs when applied lawfully. No mandatory questions; select Mark Complete & Next when ready and supply Section 2. No platform completion, reward, lab execution or installation claimed yet.

## References and expanded guides

- [HTB Getting Started](https://academy.hackthebox.com/course/preview/getting-started)
- [NIST FIPS 199](https://csrc.nist.gov/pubs/fips/199/final)
- [NIST SP 800-30 Rev. 1](https://csrc.nist.gov/pubs/sp/800/30/r1/final)
- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final)
- [NIST CSF](https://www.nist.gov/cyberframework)
- [OWASP](https://owasp.org/)
- [CIA and information assurance](Guides/CIA-and-Information-Assurance.md)
- [Risk management](Guides/Risk-Management.md)
- [Security teams](Guides/Security-Teams.md)
- [Penetration testing and reporting](Guides/Penetration-Testing-and-Reporting.md)
- [Tool reference](Guides/Infosec-Tool-Reference.md)
- [Visual library](Assets/README.md)
