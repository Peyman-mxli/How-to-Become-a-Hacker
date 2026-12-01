# Object rights and Windows privileges

[Lesson](../11-Active-Directory-Rights-and-Privileges.md)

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

## References
- [Microsoft default AD security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Privileged accounts and groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory)
- [Windows privilege constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/privilege-constants)
- [Account rights constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/account-rights-constants)
- [How UAC works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- [whoami reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Audit event 4672](https://learn.microsoft.com/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672)
Microsoft references checked December 1, 2026. Primary basis: learner-supplied HTB Section 11.