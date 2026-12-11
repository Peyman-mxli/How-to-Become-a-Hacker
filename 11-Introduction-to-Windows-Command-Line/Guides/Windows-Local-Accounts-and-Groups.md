# Windows local accounts and groups

## Accounts, groups and authorization

User accounts represent identities for authentication and access control. The course distinguishes service accounts (service/application identity), built-in accounts (OS-provisioned), local users (host account database), and domain users (directory-managed). Categories can overlap; service accounts can be local or domain identities. Windows local accounts include Administrator (local administration), DefaultAccount (system-managed account used for certain multi-user applications), Guest (limited access, normally disabled), and WDAGUtilityAccount (historical Defender Application Guard sandbox identity, availability varies by Windows feature/version). Do not enable Guest or modify built-in accounts for this exercise.

A local identity is authenticated by the local computer; domain identities are centralized in AD DS. Local identities can also be used for authorized remote access to that host. Domain membership does not grant unrestricted access or guarantee logon to every host. Group membership, ACLs, logon rights, explicit denies and resource policies determine authorization. Groups assign permissions to roles rather than individuals. Domain security groups can include other security principals and nested groups according to scope/rules; distribution groups are for distribution, not ACL authorization. Printers are directory resources rather than ordinary group members.

### Local read-only inventory

```powershell
Get-LocalUser
Get-LocalGroup
Get-LocalGroupMember -Name "Users"
Get-Command -Module Microsoft.PowerShell.LocalAccounts
```

Get-LocalUser displays Name, Enabled and Description; Enabled indicates the account is not disabled, not that all logon requirements are satisfied. Get-LocalGroup shows names/descriptions. Get-LocalGroupMember identifies ObjectClass (User/Group), Name (qualified principal) and PrincipalSource (e.g. Local, ActiveDirectory, MicrosoftAccount, or unknown). The source shows Authenticated Users and INTERACTIVE as special identities; they are not ordinary locally created users. The LocalAccounts module is unavailable in 32-bit PowerShell on 64-bit Windows.

### Local group examples in the source

| Group | Purpose |
|---|---|
| __vmware__ | VMware-specific local group |
| Access Control Assistance Operators | Authorization attribute/permission queries |
| Administrators | Broad local administrative privileges |
| Backup Operators | Backup and restore rights |
| Cryptographic Operators | Cryptographic operations |
| Device Owners | Device settings |
| Distributed COM Users | DCOM access |
| Event Log Readers | Read permitted logs |
| Guests | Restricted guest access |
| Hyper-V Administrators | Hyper-V administration |
| IIS_IUSRS | IIS worker-process access |
| Network Configuration Operators | Selected network configuration |
| Performance Log Users / Performance Monitor Users | Performance logging / monitoring |
| Power Users | Legacy compatibility group |
| Remote Desktop Users | RDP access subject to logon rights and policies |
| Remote Management Users | Permitted remote management |
| Replicator | Legacy replication role |
| System Managed Accounts Group | System-managed accounts |
| Users | Ordinary user access |

Group names/descriptions and effective permissions vary by host, language, and policy; the source output is illustrative.

### Account and group lifecycle

New-LocalUser creates an account; Set-LocalUser edits properties; Enable/Disable-LocalUser changes state; Remove-LocalUser deletes the account. New-LocalGroup, Set-LocalGroup and Remove-LocalGroup manage groups. Add/Remove-LocalGroupMember changes membership. Such changes require appropriate authorization. The source creates a passwordless example user, then sets a password and description and adds the user to Remote Desktop Users. For safe administration use a strong password supplied interactively with Read-Host -AsSecureString, least privilege, explicit authorization, approval for logon rights, and verification. A blank local password does not make an account a Microsoft online account, and default Windows policies restrict remote logon with blank passwords. No account creation, passwordless account, RDP membership change, privilege assignment or deletion is needed in this lab. Review help rather than perform these modifications.

## References
- [Local accounts](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts)
- [LocalAccounts module](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts)
- [New-LocalUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/new-localuser?view=powershell-5.1)
- [Get-LocalGroupMember](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localgroupmember)
- [Blank password restrictions](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-limit-local-account-use-of-blank-passwords-to-console-logon-only)
- [RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)
- [ActiveDirectory module](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)
- [Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser)
