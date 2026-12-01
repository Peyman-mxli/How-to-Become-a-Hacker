# Read-only privilege inspection

[Lesson](../11-Active-Directory-Rights-and-Privileges.md)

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

## References
- [Microsoft default AD security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Privileged accounts and groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory)
- [Windows privilege constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/privilege-constants)
- [Account rights constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/account-rights-constants)
- [How UAC works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- [whoami reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Audit event 4672](https://learn.microsoft.com/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672)
Microsoft references checked December 1, 2026. Primary basis: learner-supplied HTB Section 11.