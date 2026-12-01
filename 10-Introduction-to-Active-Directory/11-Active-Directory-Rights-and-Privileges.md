# 11 — Active Directory Rights and Privileges

Module 10 | Section 11/16 | December 1, 2026 | Three mandatory answers, 60 displayed XP; acceptance pending.

[Module index](README.md) · [Groups](Guides/AD-Privileged-Group-Responsibilities.md) · [Rights](Guides/AD-Rights-and-Token-Privileges.md) · [UAC](Guides/AD-UAC-and-Token-Inspection.md) · [Commands](Tools/11-AD-Privilege-Inspection.md) · [Offline explorer](Assets/11-AD-Privileges-Interactive.html)

Original study notes based on supplied lesson; Microsoft technical clarifications identified in context.

![Original framed panels](Assets/11-AD-Privileges.svg)

## Rights, privileges and policy
Object access rights are evaluated against resource security descriptors, including DACL ACEs. Privileges authorize particular system operations. User Rights Assignment includes both token privileges and logon rights; these are not identical. A directory password-reset delegation is normally an object extended access right rather than a Windows token privilege. GPO changes affecting user rights must be controlled and reviewed.

| Name | Intended operation | Security distinction |
|---|---|---|
| SeRemoteInteractiveLogonRight | Allow Remote Desktop Services sign-in | Logon right, not a token privilege; RDP configuration and deny rights also apply. |
| SeBackupPrivilege | Back up files and directories | Sensitive backup access; protect backup data and restrict operators. |
| SeDebugPrivilege | Debug programs | Sensitive process access; protected processes may impose additional restrictions. |
| SeImpersonatePrivilege | Impersonate a client after authentication | Sensitive service security context; subject to token and impersonation conditions. |
| SeLoadDriverPrivilege | Load and unload device drivers | Kernel-level risk; driver signing and platform controls still apply. |
| SeTakeOwnershipPrivilege | Take ownership of files or other objects | Ownership changes may affect authorization; not an automatic grant of every data access right. |

Excessive privileges increase impact of compromised accounts. Audit delegated GPO management, backup roles, administrative services and protected host access. No privilege manipulation, exploitation, credential access, driver loading, ownership change or GPO modification is needed.

## Default and built-in groups
The course covers 22 groups. The following independent descriptions distinguish administrative responsibilities and defensive considerations. Actual rights depend on role, effective policy and token. Not every default group is in CN=Builtin.
| Group | Responsibility and security context |
|---|---|
| Account Operators | Manage many ordinary accounts and groups; restrictions protect privileged accounts; local DC sign-in may be granted. |
| Administrators | Extensive administration on the relevant host or DC; effective access depends on context. |
| Backup Operators | Authorized backup and restore beyond ordinary file ACLs; sensitive DC access and shutdown rights. |
| DnsAdmins | Delegated DNS administration when applicable DNS role exists; review DC-hosted DNS authority. |
| Domain Admins | Domain-wide administrative authority; normally local Administrators membership on domain members. |
| Domain Computers | Default group for member computer accounts. |
| Domain Controllers | Domain controller computer accounts. |
| Domain Guests | Domain Guest and applicable guest identities. |
| Domain Users | Default primary group for ordinary domain user accounts. |
| Enterprise Admins | Forest-root group with broad forest administration. |
| Event Log Readers | Read permitted event logs; also exists on applicable member hosts. |
| Group Policy Creator Owners | Create GPOs and manage those they own or are delegated; not blanket control of every GPO or link. |
| Hyper-V Administrators | Manage virtualization; administrators controlling DC VMs must be treated as highly privileged. |
| IIS_IUSRS | IIS worker-process access grouping. |
| Pre–Windows 2000 Compatible Access | Legacy directory read compatibility; review anonymous and broad membership. |
| Print Operators | Manage applicable printers on DCs; review driver and local sign-in rights. |
| Protected Users | Additional authentication protections, subject to version and configuration; not a grant of administrative privilege. |
| Read-only Domain Controllers | RODC computer account group. |
| Remote Desktop Users | Eligibility for RDP, subject to logon rights, deny policy and configuration. |
| Remote Management Users | Applicable remote management eligibility, subject to endpoint permissions. |
| Schema Admins | Forest-root group for schema administration. |
| Server Operators | DC administration including applicable service, share and backup operations; normally empty by default. |

The supplied Server Operators sample reports Security, DomainLocal, no members, adminCount=1, critical system object and well-known SID S-1-5-32-549. The example is not live output. Domain Admins sample reports Security, Global, and several named administrative and service accounts; names and instance GUID excluded. Domain Admins typically has domain-relative RID 512. adminCount may be stale and is not sole evidence of current privilege. Membership in Backup Operators or virtualization administration controlling a DC can represent domain-compromise risk, but is not literally membership in Domain Admins. Avoid blanket advice to empty essential identity groups like Domain Users or Domain Controllers. Keep privileged operator groups narrowly populated; use separate admin accounts, protected credentials and approved access reviews.

## UAC and current process tokens
UAC (introduced in Vista) can give an administrative user a filtered token for ordinary processes and an elevated token for approved administrative tasks. Standard users may need separate administrator credentials. A disabled privilege is present in the current token but not enabled; an absent privilege is not present. A listed privilege does not by itself establish effective access. whoami /priv displays privileges of the current execution context, not every policy-assigned logon right or possible privilege of the account.

The supplied sample outputs, not executed:
| Context | Listed privileges | Enabled | Disabled |
|---|---:|---:|---:|
| Standard | 2 | 1 | 1 |
| Filtered | 5 | 1 | 4 |
| Elevated | 26 | 4 | 22 |
| BackupOperator | 3 | 1 | 2 |

### Sample privilege names

**Standard**
- SeChangeNotifyPrivilege — Enabled
- SeIncreaseWorkingSetPrivilege — Disabled

**Filtered**
- SeShutdownPrivilege — Disabled
- SeChangeNotifyPrivilege — Enabled
- SeUndockPrivilege — Disabled
- SeIncreaseWorkingSetPrivilege — Disabled
- SeTimeZonePrivilege — Disabled

**Elevated**
- SeIncreaseQuotaPrivilege — Disabled
- SeMachineAccountPrivilege — Disabled
- SeSecurityPrivilege — Disabled
- SeTakeOwnershipPrivilege — Disabled
- SeLoadDriverPrivilege — Disabled
- SeSystemProfilePrivilege — Disabled
- SeSystemtimePrivilege — Disabled
- SeProfileSingleProcessPrivilege — Disabled
- SeIncreaseBasePriorityPrivilege — Disabled
- SeCreatePagefilePrivilege — Disabled
- SeBackupPrivilege — Disabled
- SeRestorePrivilege — Disabled
- SeShutdownPrivilege — Disabled
- SeDebugPrivilege — Enabled
- SeSystemEnvironmentPrivilege — Disabled
- SeChangeNotifyPrivilege — Enabled
- SeRemoteShutdownPrivilege — Disabled
- SeUndockPrivilege — Disabled
- SeEnableDelegationPrivilege — Disabled
- SeManageVolumePrivilege — Disabled
- SeImpersonatePrivilege — Enabled
- SeCreateGlobalPrivilege — Enabled
- SeIncreaseWorkingSetPrivilege — Disabled
- SeTimeZonePrivilege — Disabled
- SeCreateSymbolicLinkPrivilege — Disabled
- SeDelegateSessionUserImpersonatePrivilege — Disabled

**BackupOperator**
- SeShutdownPrivilege — Disabled
- SeChangeNotifyPrivilege — Enabled
- SeIncreaseWorkingSetPrivilege — Disabled

Values reflect the particular course host and context; no universal default is implied. Backup Operator filtered sample does not list SeBackupPrivilege; this does not prove that account cannot hold it in another authorized context. UAC is not a substitute for least privilege.

## Read-only references
On owned Windows or authorized training system:
~~~powershell
whoami /priv
whoami /groups
whoami /all
~~~
Use ordinary PowerShell; an approved elevated PowerShell can be opened via Windows Run as administrator for comparison if needed, not required here. No privilege activation or configuration change.
For authorized domain-connected systems with ActiveDirectory module:
~~~powershell
Get-ADGroup -Identity 'Server Operators' |
    Select-Object Name,GroupCategory,GroupScope,SID
Get-ADGroup -Identity 'Domain Admins' -Properties adminCount |
    Select-Object Name,GroupCategory,GroupScope,adminCount
Get-ADGroupMember -Identity 'Domain Admins' |
    Select-Object Name,ObjectClass
~~~
-Identity selects a group; -Properties requests extra attributes; Select-Object limits output. Course also shows -Properties *; prefer minimum needed attributes. No live queries or output gathered. Avoid publishing real membership data. Security event 4672 may indicate sensitive privileges assigned at logon, not proof of abuse; auditing and permissions matter.

## Questions and Answers
Three source-supported answers supplied privately. Independent review: Administrators grants extensive local administrative access; SeBackupPrivilege supports backups; whoami /priv lists current token privileges. Public notes use independent concepts rather than copied assessment prompts because publication eligibility remains unverified. No mandatory lab. Next: submit, Mark Complete & Next, Section 12.

## References
- [Microsoft default AD security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Privileged accounts and groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory)
- [Windows privilege constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/privilege-constants)
- [Account rights constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/account-rights-constants)
- [How UAC works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- [whoami reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Audit event 4672](https://learn.microsoft.com/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672)
Microsoft references checked December 1, 2026. Primary basis: learner-supplied HTB Section 11.
