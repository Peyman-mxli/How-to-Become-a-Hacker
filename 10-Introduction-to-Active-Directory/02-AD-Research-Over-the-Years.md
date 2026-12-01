# 02 — Active Directory Research Over the Years

Module 10 | Section 2/16 | December 1, 2026 | No mandatory questions.

[Module index](README.md) · [Kerberos research concepts](Guides/AD-Kerberos-Security-Research.md) · [Replication, ACLs and trusts](Guides/AD-Replication-ACL-and-Trust-Risks.md) · [Research tool reference](Tools/02-AD-Research-Tools.md) · [Offline explorer](Assets/02-AD-Research-Interactive.html)

## Source context and objectives

The supplied lesson selects historical research and tool milestones from 2013 through 2021. It was written in January 2022: the description of noPac as recent, Empire 4, and active support for Responder and Impacket belongs to that period, not the current date. Its list is illustrative rather than exhaustive. Security researchers and defenders need continuing study because vulnerabilities, permissions, protocols and tools evolve. AD and the cloud identity environment (formerly Azure AD, now Microsoft Entra ID) are related but distinct attack surfaces.

Learn to classify historical security research by mechanism, distinguish vulnerabilities from configuration and authorization weaknesses, attribute discoveries to the source's researchers, and map each risk to evidence and defensive controls. No live target, attack execution, credential collection, or additional installation required in this section.

![Original framed historical and defensive panels](Assets/02-AD-Research.svg)

## Timeline — chronological reference

Dates and attribution follow the supplied HTB timeline, not an independently verified first-release history for every project. Tool releases and techniques are different types of milestones. Researchers not named in the source are not assigned invented attribution.

| Year | Milestone | Researcher / project | Concept | Defensive relevance |
|---|---|---|---|---|
| 2013 | Responder | Laurent Gaffie | LLMNR, NBT-NS and mDNS name-resolution poisoning research; risks from untrusted name resolution and NTLM relay. | Review name resolution dependencies; disable unnecessary fallback protocols via approved policy, require applicable signing and channel protections. |
| 2014 | Veil-PowerView | Project contributors | Directory reconnaissance via PowerShell; later PowerView in PowerSploit. | Inventory approved administrative scripts and review access to directory metadata. |
| 2014 | Kerberoasting | Tim Medin | Service-ticket material can expose weak service-account passwords to offline guessing. | Managed high-entropy credentials, least privilege, review service accounts. |
| 2015 | PowerShell Empire | Empire contributors | Post-exploitation framework; historical research platform. | Review endpoint telemetry, script logging and authorized tool execution. |
| 2015 | PowerView 2.0 | harmj0y / contributors | Expanded directory enumeration and analysis in PowerTools. | Review directory visibility and effective permissions. |
| 2015 | DCSync | Benjamin Delpy and Vincent Le Toux | Abuse of directory replication authorization to obtain sensitive replicated data. | Restrict replication rights and investigate unexpected replication requests. |
| 2015 | CrackMapExec v1.0.0 | byt3bl33d3r / contributors | Network assessment and administration toolkit. | Scope authorized access, monitor remote administration. |
| 2015 | Unconstrained delegation research | Sean Metcalf | Broad delegation can expose reusable delegated authentication material. | Avoid unnecessary unconstrained delegation; protect privileged identities. |
| 2015 | Impacket | Project contributors | Python implementations of network protocols and assessment utilities; historical release milestone, not first invention date. | Understand underlying protocols, audit authentication and service exposure. |
| 2016 | BloodHound | BloodHound researchers | Graph-based analysis of identity and access relationships; DEF CON 24 milestone. | Review relationships and remediate validated paths; control collection data. |
| 2017 | AS-REP Roasting | harmj0y | Accounts without Kerberos preauthentication can expose response material to offline password guessing. | Require preauthentication unless justified; use strong managed credentials. |
| 2017 | ACE Up the Sleeve | _wald0 and harmj0y | Research on security descriptors and delegated AD access-control rights. | Audit owner, DACL, inheritance and sensitive object permissions. |
| 2017 | A Guide to Attacking Domain Trusts | harmj0y | Research on domain trust relationships and their security implications. | Review trust direction, type, filtering and cross-boundary authorization. |
| 2018 | Printer Bug / SpoolSample | Lee Christensen | Authentication coercion associated with MS-RPRN; distinct from PrintNightmare. | Review spooler necessity and reduce relay exposure through applicable controls. |
| 2018 | Rubeus | harmj0y / contributors | Kerberos research toolkit, evolved from earlier work on Kekeo. | Monitor Kerberos behavior and protect ticket material. |
| 2018 | Not A Security Boundary: Breaking Forest Trusts | harmj0y | Research showing that trust configuration can undermine intended forest isolation. | Review inter-forest trusts; forest is the intended AD DS security boundary, not an unconditional guarantee. |
| 2018 | DCShadow | Vincent Le Toux and Benjamin Delpy | Research on abusing replication-related mechanisms to introduce unauthorized directory changes. | Protect replication infrastructure and audit directory changes and DC registration. |
| 2018 | PingCastle | Vincent Le Toux | AD security posture assessment and risk reporting; source's release milestone, exact first release not independently established. | Use reports to prioritize validated remediation, not as proof of compromise. |
| 2019 | Kerberoasting Revisited | harmj0y | DerbyCon research on further Kerberos service-account security issues. | Review service identity lifecycle and ticket encryption policy. |
| 2019 | Wagging the Dog / RBCD | Elad Shamir | Resource-based constrained delegation research; target-side delegation authorization matters. | Audit delegation configuration and who can modify resource objects. |
| 2019 | Empire 3.0 | BC Security | Python 3 revival of PowerShell Empire; source references version 4 as of Jan 2022. | Review approved tool versions, provenance, and detection controls. |
| 2020 | Zerologon | Security researchers | CVE-2020-1472, Netlogon cryptographic vulnerability. | Apply vendor security updates and enforcement; review authentication events. |
| 2021 | PrintNightmare | Security researchers | CVE-2021-34527, Print Spooler remote code execution flaw; different from Printer Bug. | Apply vendor guidance, patch and restrict unnecessary spooler services. |
| 2021 | Shadow Credentials | Elad Shamir | Abuse of key trust account mapping where object permissions and authentication conditions permit. | Audit key-credential changes, especially msDS-KeyCredentialLink, and protect sensitive object write rights. |
| 2021 | noPac | Security researchers | Combined CVE-2021-42278 and CVE-2021-42287 can lead to domain takeover in affected conditions. | Patch relevant DCs and review account creation and identity authorization policy. |

## Understanding the underlying security mechanisms

### Kerberos

Kerberos uses tickets and a Key Distribution Center (KDC). Service-ticket material encrypted under a service account key may be susceptible to offline password guessing if that account uses a weak password. Kerberoasting focuses on service identities; AS-REP Roasting focuses on accounts with Kerberos preauthentication disabled. They are distinct, although both concern password-derived cryptographic material. Merely requesting a ticket is not proof of compromise. Delegation enables a service to act on behalf of a user in supported scenarios. Unconstrained delegation is broad; constrained delegation limits permitted services; RBCD places relevant authorization on the resource account. Review permissions and application dependencies before changing delegation. Shadow Credentials research concerns key-based authentication mapping and inappropriate rights to modify key credentials, not ordinary password guessing. Affected conditions and permissions matter. gMSAs can reduce weak service password risk; not universal protection.

### Replication and access control

AD uses replication to keep directory controllers synchronized. DCSync abuses privileges that allow requesting sensitive replicated data. DCShadow concerns unauthorized directory changes through replication-related mechanisms. Neither is simply a file-copy command, and both depend on effective privileges and environment. Protect domain controllers, replication permissions and directory metadata. ACLs (lists of ACEs) can delegate rights over accounts, computers, groups and other objects. Even if an account is not a member of Domain Admins, inappropriate delegated rights may create significant indirect risk. Audit ownership, inheritance, group membership and authorized administrative workflows. Graph relationships are hypotheses for review, not guarantees of exploitability.

### Trusts and name resolution

Trusts permit authentication across domains or forests under defined conditions, not unlimited resource access. Forests are intended AD DS security boundaries; the 2018 article title describes research on conditions that undermine isolation, not a claim that all forest boundaries are meaningless. LLMNR, NBT-NS and mDNS are different name-resolution mechanisms. Spoofed responses can direct authentication to untrusted systems. NTLM relay is forwarding authentication to another service under specific conditions; it differs from acquiring a password or an NT password hash. Responder can expose challenge-response material; not every captured response equals an NT hash. Review protocol necessity, network segmentation and appropriate signing/channel-binding or extended protection requirements. Do not confuse the 2018 Printer Bug authentication coercion research with the 2021 PrintNightmare spooler code execution vulnerability.

### Historical CVEs

| Name | Identifier | Component | Risk and remediation |
|---|---|---|---|
| Zerologon | CVE-2020-1472 | Netlogon | Cryptographic authentication weakness; update affected DCs and apply vendor enforcement guidance. |
| PrintNightmare | CVE-2021-34527 | Print Spooler | Remote code execution; install fixes and review approved print configuration. |
| noPac | CVE-2021-42278 / CVE-2021-42287 | AD account naming and Kerberos PAC-related authentication | Combined weaknesses can enable domain takeover under affected conditions; November 2021 patches, December public advisory. |

A known CVE is not proof of a current system being vulnerable. Confirm actual versions, patch state, configuration, conditions and authorization.

## Tool families: purpose, not execution

| Tool | Category | Educational focus |
|---|---|---|
| Responder | Network authentication research | Name resolution and credential relay exposure |
| PowerView / Veil-PowerView | Directory reconnaissance | Objects, permissions and trust relationships |
| Empire / BC Security Empire | Adversary emulation | Endpoint and script telemetry; historical tool evolution |
| Mimikatz | Credential security research | Credential protection and replication risk |
| CrackMapExec / NetExec | Network assessment | Remote administration security |
| Impacket | Protocol implementations | Understanding Windows networking protocol behavior |
| BloodHound | Graph analytics | Mapping and prioritizing identity relationships |
| SpoolSample | Historical proof of concept | Authentication coercion risk |
| Rubeus | Kerberos research | Ticket and authentication security |
| PingCastle | Posture assessment | Risk indicators, baseline review and remediation |

The source's PowerTools/PowerView history includes deprecated repositories. A framework name is not authorization to use it. Inspect provenance, licenses, scope and data handling. No tool download, installation, execution, collection or exploit recipe provided. Tool-specific active testing is outside today's introductory lesson.

## Independent defensive verification example

Optional read-only reference on an authorized Windows system, not homework:
~~~powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4768,4769,5136} -MaxEvents 20 |
    Select-Object TimeCreated,Id,ProviderName
~~~
4768 concerns TGT requests; 4769 concerns service ticket requests; 5136 concerns directory object modification. Their availability and fields depend on auditing, permissions, host role and Windows version. Absence of events is not proof of absence of attacks; a single event is not proof of compromise. Correlate approved changes, identity, source host and time. Never export real credentials or sensitive directory logs to the public portfolio. No command run.

## Professional security research workflow

Define authorization and scope -> understand protocol and documented behavior -> identify candidate risks -> gather minimal approved evidence -> distinguish observed from inferred -> validate with safe tests approved by the owner -> recommend mitigation -> retest and document residual risk. Prioritize business impact and exposure, not the historical fame of a tool. Combine least privilege, patch management, segmentation, protected identities, logging and recovery. For hypothetical UniTrack and ProTrack-MX deployments, review role delegation, service identity privileges and audit changes; no actual project change or assessment.

## Supplemental verification and references

Selected external references retrieved December 1, 2026 (search results; not an exhaustive link or release-history audit):

- [SpecterOps Shadow Credentials, June 17, 2021](https://specterops.io/blog/2021/06/17/shadow-credentials-abusing-key-trust-account-mapping-for-account-takeover/): research confirms the key-credential mapping context.
- [CERT-EU 2021-077, December 21, 2021](https://cert.europa.eu/publications/security-advisories/2021-077/): combined noPac CVEs, November fixes and December advisory.
- [Microsoft KB5008380](https://support.microsoft.com/en-us/servicing/os/windows-server/2021/11/kb5008380-authentication-updates-cve-2021-42287): PAC-related authentication updates.
- [Microsoft Defender for Identity accounts security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/accounts): replication permission and delegation review.
- [NetExec README](https://github.com/Pennyw0rth/NetExec/blob/main/README.md): contributor/project continuation context for CrackMapExec.

Course-supplied references for further reading, not individually verified in this session:
- [Responder](https://github.com/SpiderLabs/Responder)
- [Veil-PowerView](https://github.com/darkoperator/Veil-PowerView/commit/fdfd47c0a1e06e529bf31c93da7caed3479d08e1)
- [PowerSploit](https://github.com/PowerShellMafia/PowerSploit)
- [Tim Medin's Kerberoasting research (researcher link supplied)](https://twitter.com/timmedin)
- [PowerShell Empire](https://github.com/EmpireProject/Empire)
- [PowerView 2.0](https://blog.harmj0y.net/redteaming/powerview-2-0/)
- [PowerTools](https://github.com/PowerShellEmpire/PowerTools/)
- [Mimikatz (DCSync historical context)](https://github.com/gentilkiwi/mimikatz/)
- [CrackMapExec releases](https://github.com/byt3bl33d3r/CrackMapExec/releases?page=3)
- [Unconstrained delegation research](https://adsecurity.org/?p=1667)
- [Impacket historical releases](https://github.com/SecureAuthCorp/impacket/releases?page=2)
- [BloodHound research](https://wald0.com/?p=68)
- [DEF CON 24 talk](https://www.youtube.com/watch?v=wP8ZCczC1OU)
- [AS-REP research](https://blog.harmj0y.net/activedirectory/roasting-as-reps/)
- [ACE Up the Sleeve](https://www.slideshare.net/harmj0y/ace-up-the-sleeve)
- [Domain trust research](https://blog.harmj0y.net/redteaming/a-guide-to-attacking-domain-trusts/)
- [SpoolSample](https://github.com/leechristensen/SpoolSample)
- [Rubeus research](https://blog.harmj0y.net/redteaming/from-kekeo-to-rubeus/)
- [Forest trust research](https://blog.harmj0y.net/redteaming/not-a-security-boundary-breaking-forest-trusts/)
- [DCShadow](https://www.dcshadow.com/)
- [PingCastle historical repository](https://github.com/vletoux/pingcastle)
- [Kerberoasting Revisited](https://www.slideshare.net/harmj0y/derbycon-2019-kerberoasting-revisited)
- [Wagging the Dog](https://shenaniganslabs.io/2019/01/28/Wagging-the-Dog.html)
- [BC Security Empire](https://github.com/BC-SECURITY/Empire)
- [Zerologon article](https://blog.malwarebytes.com/exploits-and-vulnerabilities/2021/01/the-story-of-zerologon/)
- [PrintNightmare background](https://en.wikipedia.org/wiki/PrintNightmare)
- [Shadow Credentials original research](https://posts.specterops.io/shadow-credentials-abusing-key-trust-account-mapping-for-takeover-8ee1a53566ab)
- [Secureworks noPac](https://www.secureworks.com/blog/nopac-a-tale-of-two-vulnerabilities-that-could-end-in-ransomware)

Do not interpret the source's Jan 2022 version/support statements as current. NetExec is a later community continuation of CrackMapExec, not an assumption that every fork or old script remains maintained. The source uses Azure AD, now Microsoft Entra ID. No current release numbers inferred; no download, execution, or installation of offensive tooling.

## Questions and Answers

No mandatory questions or practical exercise supplied. No submission required. No tools installed, no live commands executed, no platform XP claimed. Next: Mark Complete & Next and provide Section 3/16.
