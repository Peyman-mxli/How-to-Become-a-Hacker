# PowerShell AD user queries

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

## References
- [Local accounts](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts)
- [LocalAccounts module](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts)
- [New-LocalUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/new-localuser?view=powershell-5.1)
- [Get-LocalGroupMember](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localgroupmember)
- [Blank password restrictions](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-limit-local-account-use-of-blank-passwords-to-console-logon-only)
- [RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)
- [ActiveDirectory module](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)
- [Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser)
