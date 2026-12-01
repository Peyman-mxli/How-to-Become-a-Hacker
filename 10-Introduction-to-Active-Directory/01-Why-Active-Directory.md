# 01 — Why Active Directory?

Module 10 | Section 1/16 | December 1, 2026 | No mandatory questions supplied.

[Module index](README.md) · [Architecture primer](Guides/AD-Architecture-Primer.md) · [History and identity evolution](Guides/AD-History-and-Identity.md) · [Security foundations](Guides/AD-Defense-in-Depth.md) · [Read-only commands](Tools/01-AD-Identity-and-Discovery.md) · [Offline explorer](Assets/01-AD-Interactive.html)

## Why learn AD?

Active Directory Domain Services (AD DS) centralizes organizational identity, directory information and access administration across a Windows network. A distributed hierarchical directory can scale to large environments and can be expanded with additional domains when justified. Domain controllers host directory replicas, authenticate identities and support directory queries. The directory is not a storage replacement for all business files: it can contain objects or references used to locate and authorize access to resources. The source discusses users, computers, groups, network devices, shares, GPOs, devices and trusts.

![Original educational diagrams](Assets/01-AD-Foundations.svg)

| Concept | Purpose |
|---|---|
| Forest | Collection of domains sharing schema, configuration and forest-wide directory capabilities; major security boundary |
| Domain | Directory partition and identity administration scope |
| Domain controller (DC) | Hosts directory services and authenticates domain principals |
| OU | Logical organizational container; delegation and GPO links |
| User / computer / service account | Identity represented by directory objects |
| Security group | Group membership supports resource authorization |
| GPO | Centrally administered configuration, subject to link scope/filtering |
| Trust | Authentication relationship; does not grant every resource permission |
| File share | Resource with its own SMB and NTFS access checks |
| Schema | Defines allowed object classes and attributes |

Illustrative fictional domain: corp.example; Marketing, Sales, HR OUs; separate HR group for resource permissions. The supplied course diagram depicts enterprise-wide domain policy, GPO application settings and departmental OUs with a server, application library and file share. Original diagrams re-express these concepts rather than copying the source graphic. OUs organize objects, not file-system documents, and GPOs are not file ACLs. Source diagram link: https://cdn.services-k8s.prod.aws.htb.systems/content/modules/74/whyad5.png ; credited source https://dbaontap.com/2016/11/25/oem13c-roles-ad-groups/active-directory/

## Authentication versus authorization

Authentication establishes identity. Authorization determines permitted actions on a resource. An employee may authenticate to the domain but fail the HR share authorization check. A domain user token contains identity and group information, and the resource uses its own ACL and other applicable controls. Domain membership is not equivalent to administrative privilege. Kerberos is a common domain authentication protocol; NTLM remains relevant in some environments. LDAP is a directory access protocol, not synonymous with Kerberos; DNS helps clients locate DCs. Protocol specifics come in later lessons.

## Distributed directory and visibility

The course characterizes AD as a large read-only database accessible by ordinary domain users. Clarification: normal writable DCs host a writable replicated directory, while read-only DCs (RODCs) have special replication and credential-caching behavior. Standard authenticated users typically can read many objects and attributes, but not all sensitive attributes, passwords, or every object. ACLs determine actual directory operations. Standard users can have limited permitted writes to certain objects/attributes; administrators can delegate more rights. Authenticated access is not anonymous access. Reading ordinary metadata is intentional functionality, not automatically a vulnerability. Do not expose secrets in broadly readable fields.

A directory's useful visibility can reveal user/group structure and service relationships, making misconfiguration consequential. Lateral movement refers to gaining access to additional systems or identities; vertical escalation refers to increasing privilege. Both are conditional, not guaranteed by ordinary domain access. A basic account does not automatically yield domain administrator privileges. A hypothetical compromised standard identity may expose directory metadata; defenders should minimize reachable resources and excessive rights, protect privileged sessions and monitor unusual access. No exploit commands, unauthorized enumeration or live target scans.

## Why defenders and assessors care

The course cites an approximate 95% Fortune 500 adoption figure and over 400 Conti ransomware attacks. These are historical source claims, not independently verified current statistics. The source also highlights phishing, ransomware, backwards compatibility, Exchange-related risk, misconfiguration and privileged access. The lesson is not that all AD systems are compromised; risk depends on versions, configuration, exposure, permissions and controls.

| Historical example | Technical issue | Defensive lesson |
|---|---|---|
| Zerologon (CVE-2020-1472, 2020) | Netlogon cryptographic authentication flaw | Apply vendor patches/enforcement; protect DC access and monitor authentication |
| PrintNightmare (CVE-2021-34527, 2021) | Windows Print Spooler remote code execution vulnerability | Apply vendor fixes, review print policy and service necessity |
| noPac (CVE-2021-42278 and CVE-2021-42287, 2021) | Combined AD identity/authentication weaknesses could lead to domain takeover | Patch all relevant DCs, review computer-account policy and identity events |
| Conti ransomware | Course's historical example of identity compromise and lateral spread | Segment networks, limit privileged identities, maintain tested isolated backups |

CERT-EU documented combined noPac vulnerabilities in December 2021; patches were released in November 2021. Microsoft identifies Zerologon as a Netlogon flaw and PrintNightmare as a Print Spooler vulnerability. No active exploit demonstration or claim that these historical weaknesses remain present in any current environment. The course links the CISA Conti advisory; the adoption and attack-count figures are retained only as attributed historical context. Vulnerability research and testing require explicit scope.

## Defense in depth

1. Maintain asset inventory and timely supported security updates.
2. Separate privileged and ordinary accounts; apply least privilege and narrow delegation.
3. Restrict administrative access paths; protect domain controllers and identity-management systems.
4. Segment network access and reduce unnecessary services.
5. Use managed service identities when supported; review authorization and credential exposure.
6. Monitor identity and directory changes, authentication and relevant events.
7. Test backups and identity recovery; document changes and rollback.

Microsoft recommends least-privilege role-based administration across directory and dependent infrastructure. Changes may break authentication, DNS, replication or application compatibility, so test and stage them before deployment. Security tools support analysis; understanding directory architecture and interpreting evidence are more important than simply running a scanner.

## History of Active Directory — source claims and supplemental corrections

| Date | Milestone / clarification |
|---|---|
| Pre-1993 | X.500 directory standard family and earlier network directory ideas; RFC history is not LDAP history |
| July 1993 | RFC 1487 specifies X.500 LDAP; the source's 1971 LDAP date is incorrect |
| 1990s | Source discusses LAN Manager, OS/2, NT evolution, Ed Iacobucci, Novell Directory Services (1993), LDAP and Kerberos; no claim that Windows NT 3.0 shipped in 1990 |
| 1997 | Source reports first AD beta; LDAPv3 standardized in RFC 2251 in 1997; later LDAPv3 specification RFC 4510 series |
| 2000 | AD DS first shipped in Windows 2000 Server |
| 2003 | Forest/domain functional levels and expanded capabilities, including cross-forest trusts; forests existed before 2003 |
| 2003 R2 | AD FS first introduced (not 2008); subsequent Server 2008 releases expanded federation |
| 2008 R2 | Standalone managed service accounts introduced |
| 2012 | Group managed service accounts (gMSAs) supported, not first introduced in 2016 |
| 2016 era | Source highlights ongoing security and cloud/hybrid integration improvements; no claim Azure AD Connect or gMSA was first released in 2016 |
| Present identity terminology | Microsoft Entra ID (formerly Azure AD), Microsoft Entra Connect (formerly Azure AD Connect); not identical to AD DS |

These corrections are supplementary research, not silently substituted course wording. Windows 2000 Server is the proper product name, not Windows Server 2000. The supplied biographical and beta details are attributed source context, not independently verified. References below substantiate LDAP publication, AD release, forest functional levels, federation and gMSA dates.

## Federation, service accounts and hybrid identity

AD FS enables claims-based federation: an identity provider authenticates a user, issues a signed security token containing claims, and a relying party validates it and maps claims to application access. SSO can reduce repeated interactive logins but does not eliminate authorization, token expiry or trust validation. Kerberos service tickets and federation tokens are distinct concepts. gMSAs use managed high-entropy passwords and controlled authorized hosts; this helps reduce risk from weak manually managed service passwords, including offline password guessing against service-ticket material (Kerberoasting). gMSAs are not immune to all credential theft or misuse, and authorized password retrieval and resource permissions matter. No credential collection or password-cracking example.

AD DS on-premises, AD FS federation, Microsoft Entra ID cloud directory/identity and Microsoft Entra Connect hybrid synchronization are distinct components. Synchronization, federation, password hash sync, pass-through authentication and SSO are not interchangeable; deployments use different options. The source refers to Office 365; Microsoft 365 naming is familiar in modern environments. No cloud connection or migration performed.

## Supplemental read-only introduction to tools

No practical exercise required in Section 1. These optional reference commands explain concepts without requiring new packages. Local checks are safe on the learner's own Windows system:
~~~powershell
whoami
whoami /user
Get-CimInstance Win32_ComputerSystem |
    Select-Object Name,Domain,PartOfDomain
Get-Module -ListAvailable ActiveDirectory
~~~
PartOfDomain distinguishes a joined computer from a workgroup. Domain alone is not proof of membership. On an authorized domain-connected system with the AD PowerShell module and suitable connectivity/permissions:
~~~powershell
Get-ADDomain
Get-ADForest
Get-ADRootDSE
~~~
These read domain, forest and root directory metadata respectively. They do not join a domain, modify it or prove vulnerability. AD module availability depends on RSAT/server features; do not install for this section. No query was executed. Use fictional corp.example only for documentation; do not assume it resolves. Do not reuse an expired target from the Windows assessment.

## Project connection

Hypothetical UniTrack/ProTrack-MX identity integration: central identity provider, application-specific role mapping, separate student/teacher/admin authorization, constrained service identity and audit logs. Authentication through enterprise identity does not automatically grant application roles. No change to either project; no claim of actual AD deployment.

## References

Retrieved December 1, 2026:
- [Microsoft AD DS overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services)
- [Microsoft AD logical model](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/understanding-the-active-directory-logical-model)
- [Microsoft AD protocol introduction](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/bacff5f1-9127-457b-877c-db97b1e1802f)
- [RFC 1487, July 1993](https://www.rfc-editor.org/info/rfc1487/)
- [Microsoft forest functional levels](https://learn.microsoft.com/en-us/troubleshoot/windows-server/identity/raise-active-directory-domain-forest-functional-levels)
- [Microsoft AD FS release FAQ](https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/faq-on-adfs---part-1/256292)
- [Microsoft Windows Server 2012 AD DS changes](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831477%28v%3Dws.11%29)
- [Microsoft secure gMSAs](https://learn.microsoft.com/en-us/entra/architecture/service-accounts-group-managed)
- [Microsoft Entra Connect](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect)
- [CERT-EU noPac advisory](https://cert.europa.eu/publications/security-advisories/2021-077/)
- [Microsoft PrintNightmare guidance](https://www.microsoft.com/en-us/msrc/blog/2021/07/clarified-guidance-for-cve-2021-34527-windows-print-spooler-vulnerability)
- [CERT-EU Zerologon advisory](https://cert.europa.eu/publications/security-advisories/2020-046/)
- [Microsoft AD security best practices](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory)
- [Get-ADDomain](https://learn.microsoft.com/powershell/module/activedirectory/get-addomain), [Get-ADForest](https://learn.microsoft.com/powershell/module/activedirectory/get-adforest), [Get-ADRootDSE](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adrootdse)

Course-supplied additional references (not independently reviewed in full):
- [HTB Introduction to AD](https://academy.hackthebox.com/course/preview/introduction-to-active-directory)
- [Secureworks noPac](https://www.secureworks.com/blog/nopac-a-tale-of-two-vulnerabilities-that-could-end-in-ransomware)
- [CISA Conti advisory, historical PDF](https://www.cisa.gov/sites/default/files/publications/AA21-265A-Conti_Ransomware_TLP_WHITE.pdf)

## Questions and Answers

No mandatory questions or practical tasks were supplied for this introductory section. No answer submission required. Optional conceptual commands are not executed or required. Next: Mark Complete & Next and provide actual Section 2. Platform completion not yet confirmed.
