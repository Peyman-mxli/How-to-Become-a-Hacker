# Default and privileged group responsibilities

[Lesson](../11-Active-Directory-Rights-and-Privileges.md)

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

## References
- [Microsoft default AD security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Privileged accounts and groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory)
- [Windows privilege constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/privilege-constants)
- [Account rights constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/account-rights-constants)
- [How UAC works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- [whoami reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Audit event 4672](https://learn.microsoft.com/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672)
Microsoft references checked December 1, 2026. Primary basis: learner-supplied HTB Section 11.