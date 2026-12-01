# 12 — Security in Active Directory

Module 10 | Section 12/16 | December 1, 2026 | Two questions, 40 displayed XP; acceptance pending.

[Module index](README.md) · [Identity hardening](Guides/AD-Identity-and-Credential-Hardening.md) · [Policy](Guides/AD-Group-Policy-and-Application-Control.md) · [Operations](Guides/AD-Operational-Hardening-and-Auditing.md) · [Commands](Tools/12-AD-Hardening-Inspection.md) · [Offline explorer](Assets/12-AD-Security-Interactive.html)

![Original framed hardening atlas](Assets/12-AD-Security.svg)

## CIA triad and defense in depth
Confidentiality restricts information to authorized identities. Integrity protects accuracy and authorized modification. Availability keeps required services and data accessible. The course describes tradeoffs in centralized directory design; this is its framing, not a claim that availability or confidentiality always outranks integrity. A usable directory needs all three. Defense in depth combines asset inventory, patches, configuration control, endpoint security, training, segmentation, least privilege, monitoring and tested recovery. AD hardening is an ongoing operational process, not a single tool or setting.

## Course hardening measures
| Measure | Purpose |
|---|---|
| LAPS | Unique rotating local administrator passwords per device; tightly control recovery access. |
| Audit policy and monitoring | Collect and correlate account, object, logon and policy events; investigate anomalies. |
| Group Policy security settings | Centralize account, local, application and advanced audit configuration. |
| Update management | Inventory hosts, pilot updates, monitor coverage and remediate missing patches. |
| gMSA | Domain-managed service identity with automatic password rotation and authorized host retrieval. |
| Security groups | Grant narrowly scoped resource permissions and rights through managed membership. |
| Account separation | Separate everyday and privileged identities, credentials and administrative endpoints. |
| Password and MFA policy | Long unique passwords, common-password screening, password manager and appropriate MFA. |
| Limit Domain Admin usage | Restrict privileged sign-in to approved identity infrastructure and secure admin endpoints. |
| Stale object review | Identify inactive accounts and computers; validate dependencies before disabling or removal. |
| Permission and access review | Review privileged memberships, local administrators, shares and delegated rights. |
| Audit policies and logging | Detect anomalous patterns with centralized logs, baselines and alert triage. |
| Restricted Groups | Enforce carefully scoped group membership policy with testing and recovery. |
| Server role separation | Avoid unrelated services on DCs; isolate web, mail and database roles as appropriate. |
| Local admin and RDP limits | Grant access only for approved users, systems and business needs. |

## Local and service identity protection
LAPS (Local Administrator Password Solution) manages unique rotating local administrator credentials, reducing risk from shared local passwords. The course mentions 12/24-hour examples; rotation intervals and recovery permissions must be configured for business needs. Modern update: native Windows LAPS is built into supported Windows releases; legacy Microsoft LAPS is deprecated as of Windows 11 23H2 and later. Native LAPS supports appropriate AD or Entra backup and AD password encryption where prerequisites are met. Do not retrieve, print or publish passwords. Rotation limits one pathway, not every lateral movement technique.
A group Managed Service Account (gMSA) is a domain-managed service identity for eligible workloads on one or multiple authorized hosts. The course describes a domain-generated 120-character password and automatic rotation. Host authorization to retrieve managed credentials and the account's service permissions remain sensitive. gMSA reduces manual password handling, not all service-account risk. Use only required privileges, review permitted hosts and service compatibility. No deployment or secrets accessed.
Separate daily user and privileged administrator accounts (fictional alex and alex_adm), with different credentials. Use hardened administrative endpoints and restrict privileged logons. Course recommends Domain Admins sign in only to DCs rather than general endpoints; modern guidance also supports dedicated secure administrative hosts for authorized administration. Protect administrative workstations as part of the identity tier. Long unique passphrases or generated passwords and common-password screening are more useful than relying on complexity alone. Course recommends at least 12 characters for ordinary users and longer for privileged accounts; actual minimums should follow current organizational standards and threat model. Use MFA at appropriate remote-access and privileged identity boundaries, preferably phishing-resistant when supported. RDP MFA alone does not cover other authentication paths.

## Group Policy and application control
GPOs link to sites, domains and OUs; apply to users and computers subject to security filtering and other conditions. They do not link directly to security groups. Course categories:
| Policy | Purpose |
|---|---|
| Account Policies | Password, lockout and Kerberos settings |
| Local Policies | Audit, user-right assignments and security options |
| Software Restriction Policies | Legacy software execution restrictions |
| Application Control Policies | Control eligible executable, installer, script and packaged app execution |
| Advanced Audit Policy Configuration | Granular audit subcategories for access, logon, policy and privilege events |

Domain account password policy is not an arbitrary per-OU password policy; fine-grained policies can target eligible users/global security groups. AppLocker can apply rules to users/groups on targeted computers; App Control for Business is a separate stronger application-control option for supported environments. Blocking CMD or PowerShell alone does not create a robust security boundary. Test policy in audit mode and staged pilots before enforcement. No policy changes.

Restricted Groups has Members and Member Of semantics. Members list can remove existing unlisted memberships; Member Of specifies required parent memberships. Review scope, break-glass recovery and unintended removals. Avoid blanket Domain Admin membership on general systems; minimize local admin and RDP rights. Security groups grant role-based authorization, subject to actual ACLs, scope, token and host policy.

## Operational hardening and monitoring
WSUS (Windows Server Update Services) provides controlled update distribution. Configuration Manager (historically SCCM) provides more extensive management and uses WSUS for applicable software-update infrastructure. Modern update: WSUS is deprecated with no new features, but Microsoft continues production support and security/quality updates according to lifecycle. Inventory OS support, pilot patches, prioritize critical fixes, monitor compliance and plan recovery. Configuration Manager licensing is separate; no purchase or installation needed.
Log account creations, membership changes, password resets, policy changes, directory object changes, authentication failures and sensitive privilege events. Centralize logs, protect retention and correlate patterns; one event alone does not prove an attack. Example signals: 4625 failed logon, 4720 user creation, 4728 global group member added, 4732 local group member added, 4756 universal group member added, 5136 directory object modification, 4769 service ticket request, 4672 special privileges at logon. Availability of events depends on audit configuration; 4769 is common legitimate activity and not proof of Kerberoasting. 
Review stale users, computers and service identities, validate activity and dependencies, disable under approval, retain or delete according to policy. lastLogonTimestamp can be approximate; do not base destructive actions on it alone. Audit privileged groups, local administrators, delegated ACLs, file shares, GPO ownership and remote-access rights. Limit unnecessary DC roles; separate IIS/web, Exchange and database workloads as appropriate. Network segmentation and protected backups limit impact and improve recovery. No live audit or configuration changes performed.

## Optional read-only inspection reference
On an owned Windows machine or authorized lab only:
~~~powershell
whoami /groups
gpresult /r
auditpol /get /category:*
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 10 HotFixID,InstalledOn
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625,4672} -MaxEvents 10 |
    Select-Object TimeCreated,Id
~~~
gpresult /r shows summary resultant policy; auditpol /get reads audit policy; Get-HotFix does not inventory every update; event access may require authorization. No command execution required. Do not export real identity details or secrets.

## Application comparison
Hypothetical UniTrack and ProTrack-MX: separate administrator identities and permissions, MFA, strong password controls, audit records, patch management, limited service permissions and tested recovery. No project changes.

## Questions and Answers
Two source-supported answers supplied privately (40 displayed XP). Independent review: integrity is the CIA objective concerned with accurate and authorized data changes; application control policies govern software execution. Exact copied assessment prompts excluded from public notes because publication eligibility remains unverified. Next: submit and Mark Complete & Next; Section 13.

## References
- [Microsoft AD security best practices](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory)
- [Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)
- [App Control and AppLocker](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/appcontrol-and-applocker-overview)
- [AppLocker rule management](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/working-with-applocker-rules)
- [WSUS overview](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- [Service accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts)
- [gMSA management](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/getting-started-with-group-managed-service-accounts)
- [Restricted Groups policy](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/description-of-group-policy-restricted-groups)
- [Secure administrative hosts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/implementing-secure-administrative-hosts)
Microsoft search results checked December 1, 2026. Primary material: learner-supplied HTB Section 12.
