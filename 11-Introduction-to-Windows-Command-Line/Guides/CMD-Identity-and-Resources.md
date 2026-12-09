# Identity and resources

## Current identity, token privileges and groups

```cmd
whoami
whoami /priv
whoami /groups
whoami /all
```

WHOAMI prints the current security identity, conventionally authority\\user (computer or domain). It reports the current process token rather than all identities or entitlements in the organization. The course shows a local training account; its name is illustrative and does not establish the hostname of the current exercise.

| Example privilege | Meaning | Sample state |
|---|---|---|
| SeShutdownPrivilege | Shut down system | Disabled |
| SeChangeNotifyPrivilege | Bypass traverse checking (not arbitrary file access) | Enabled |
| SeUndockPrivilege | Undock machine | Disabled |
| SeIncreaseWorkingSetPrivilege | Increase process working set | Disabled |
| SeTimeZonePrivilege | Change time zone | Disabled |

A disabled privilege listed in a token is distinct from an absent privilege. Enabled does not imply administrator or unrestricted access; access checks and policy still apply.

WHOAMI /GROUPS prints group names, type, SID and attributes. Source examples include Everyone (S-1-1-0), BUILTIN Users (S-1-5-32-545), Performance Log Users (S-1-5-32-559), Interactive, Console Logon, Authenticated Users, This Organization, Local account, LOCAL, NTLM Authentication, and Medium Mandatory Level (S-1-16-8192). These include group memberships, logon identifiers and an integrity label, which is not an ordinary group. Mandatory/enabled attributes describe token membership; deny-only memberships may occur in other tokens. Medium integrity alone does not prove all permissions. /all combines identity, SID, groups and privileges. Distinguish account database membership from the current token, which may not reflect later changes until a new logon.

## Local users and groups

```cmd
net user
net localgroup
net group
net helpmsg 3515
```

NET USER without additional arguments lists accounts in the local account database on a member workstation, not all users who ever signed in. The source lists Administrator, DefaultAccount, Guest, a training user and WDAGUtilityAccount. Presence does not imply enabled status or usable credentials. NET LOCALGROUP lists local groups; examples include Administrators, Users, Backup Operators, Event Log Readers, Remote Desktop Users, Remote Management Users, Hyper-V Administrators, IIS_IUSRS, Network Configuration Operators, Performance Log/Monitor Users and others. A list of groups is not a list of current user's memberships; use WHOAMI /GROUPS for the latter. NET GROUP concerns domain groups and may require a domain controller or /domain with appropriate reachability and authorization. The lesson's standalone workstation returned error 3515 when NET GROUP was run; NET HELPMSG 3515 explains it. Domain membership alone does not mean every domain user can log on to every host; logon rights, policy, account status and authentication matter.

## Shared resources

```cmd
net share
net view
```

NET SHARE lists resources shared by the local host, subject to rights. Source examples are C$ (administrative drive share), ADMIN$ (Windows directory), IPC$ (IPC), and Records (a custom share with a remark). A listed share is not evidence of effective access. Both SMB share permissions and NTFS permissions matter; do not read, write or alter resources without approved scope. NET VIEW reports discoverable computers/resources where network services and discovery permit; output may be empty or fail because of configuration, permissions or connectivity. It is not a complete resource inventory. No remote share access or modification was performed.

## Defensive interpretation

Log collection, process telemetry, EDR (endpoint detection and response) and NIDS (network intrusion detection system) can provide context for investigation. CMD and NET commands are legitimate administration tools; a command alone is not proof of compromise. Review account, parent process, host, time, frequency, scope and supporting events. Avoid blanket detection conclusions and distinguish findings from inferred risk.
- [Microsoft systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo)
- [Microsoft hostname](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/hostname)
- [Microsoft ver](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ver)
- [Microsoft ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [Microsoft arp](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/arp)
- [Microsoft whoami](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Microsoft net user](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/net-user)
- [Microsoft NET command overview](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/net-commands-on-operating-systems)
- [Windows command catalogue](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
