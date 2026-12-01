# UAC and token inspection

[Lesson](../11-Active-Directory-Rights-and-Privileges.md)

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

## References
- [Microsoft default AD security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Privileged accounts and groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory)
- [Windows privilege constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/privilege-constants)
- [Account rights constants](https://learn.microsoft.com/en-us/windows/win32/secauthz/account-rights-constants)
- [How UAC works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works)
- [whoami reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Audit event 4672](https://learn.microsoft.com/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672)
Microsoft references checked December 1, 2026. Primary basis: learner-supplied HTB Section 11.