# 13 — User and Group Management

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](12-All-About-Cmdlets-and-Modules.md)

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

## Active Directory and domain administration

AD DS provides centralized directory identities, authentication, group membership and policy/resource management. It was studied in Module 10; this lesson focuses on PowerShell. ActiveDirectory is Microsoft's module for directory operations, normally available with AD DS/AD LDS administration tools. RSAT means Remote Server Administration Tools. The course demonstrates installing all RSAT components and also identifies the targeted AD DS/LDS feature. Prefer an approved minimal feature installation on a supported Windows client, not all features. Windows Server uses role/feature installation tools. Do not install anything on the current lab just to solve a read-only question.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Get-Command Get-ADUser
```

Get-ADUser queries domain user objects. -Identity accepts DN, GUID, SID or sAMAccountName. -Filter accepts AD filter expressions. The course demonstrates all users (-Filter *), one specific account by identity, and matching email suffix. Prefer narrowly scoped queries to reduce data collection. -Properties retrieves additional attributes. Format-Table is final presentation, whereas Select-Object preserves selected properties for later processing.

```powershell
Get-ADUser -Filter 'GivenName -eq "Example"' | Select-Object GivenName,Surname,SamAccountName
```

This is a fictional read-only example on an authorized directory, not an actual result.

| Attribute | Meaning |
|---|---|
| DistinguishedName | Full directory object name including container/domain path |
| Enabled | Whether account is enabled |
| GivenName / Surname | First / last name attributes |
| Name | Object naming attribute |
| ObjectClass | Object type |
| ObjectGUID | Unique directory object identifier |
| SamAccountName | Legacy account logon name |
| SID | Security identifier |
| UserPrincipalName | User principal logon name |
| Mail / EmailAddress | Email attribute |
| Title / Office / Description | Business metadata |

The lesson's example users and domain values are illustrations, not the actual target directory. New-ADUser creates a directory user; -Name specifies the object name, not necessarily an explicit sAMAccountName (use -SamAccountName when needed). -GivenName, -Surname, -Office, -OtherAttributes, -AccountPassword and -Enabled configure properties. OtherAttributes uses a hashtable of LDAP attribute names and values. Read-Host -AsSecureString prompts without echoing plaintext. Set-ADUser changes properties including Description; verify via Get-ADUser -Properties Description. Creating enabled accounts requires a valid password and delegated authority. No directory writes, new accounts or group changes are required here.

### Defensive relevance

Excessive privileges, unnecessary membership, nested groups and weak credentials increase exposure. Review access with least privilege, periodic entitlement review, account lifecycle management, strong authentication and logging. BloodHound is mentioned by the source as graph analysis of AD relationships; no collector deployment or privilege escalation is needed for this exercise.

## Mandatory lab — verified December 10, 2026

The learner supplied a PowerShell prompt in the newly specified training account's profile, consistent with successful access; the actual SSH negotiation, hostname and independent host-key verification were not shown. The following read-only module inventory was executed:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

Observed: Manifest module ActiveDirectory version 1.0.1.0 under the WindowsPowerShell system Modules directory. No RSAT installation or module configuration change was needed.

The learner then executed a targeted equality filter on GivenName and selected GivenName, Surname and SamAccountName using the object pipeline. The following equivalent example substitutes a fictional name for the assessment query:

```powershell
Get-ADUser -Filter 'GivenName -eq "Example"' | Select-Object GivenName,Surname,SamAccountName
```

The actual query returned exactly one matching directory user with a populated surname and account name. The learner-provided output verified the surname, and the answer was supplied privately. No account or group changes, privilege changes or RSAT installation were performed in the recorded practical. Temporary endpoint, credentials and exact assessment record are intentionally omitted. Three substantive responses supplied privately; 90 available question XP, platform acceptance and earned XP not confirmed. Next topic: files, folders and other objects.

## Learning aids

![Eight original panels](Assets/13-User-and-Group-Management.svg)

- [Local accounts and groups](Guides/Windows-Local-Accounts-and-Groups.md)
- [Active Directory user queries](Guides/PowerShell-AD-User-Queries.md)
- [Command reference](Tools/13-User-and-Group-Commands.md)
- [Three offline views](Assets/13-User-and-Group-Interactive.html) — browser runtime not tested.

## References
- [Local accounts](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts)
- [LocalAccounts module](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts)
- [New-LocalUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/new-localuser?view=powershell-5.1)
- [Get-LocalGroupMember](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localgroupmember)
- [Blank password restrictions](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-limit-local-account-use-of-blank-passwords-to-console-logon-only)
- [RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)
- [ActiveDirectory module](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)
- [Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser)
