# Active Directory administration command reference

[Lesson 14](../14-AD-Administration-Guided-Lab-Part-I.md)

All identifiers below are fictional; run only in an authorized environment. The complete ordered walkthrough is in the lesson.

| Command | Purpose | Mutation? |
|---|---|---|
| whoami | Session identity | No |
| Import-Module ActiveDirectory | Load cmdlets in session | No directory write |
| Get-ADDomain | Domain identity | No |
| Get-ADOrganizationalUnit | Verify OU DN | No |
| Read-Host -AsSecureString | Interactive secret | No directory write |
| New-ADUser | Provision approved user | Yes |
| Get-ADUser -Properties pwdLastSet,LockedOut | Inspect state | No |
| Remove-ADUser -WhatIf | Preview removal | No |
| Remove-ADUser -Confirm:$true | Confirm approved deletion | Yes |
| Unlock-ADAccount | Unlock when needed | Yes |
| Set-ADUser -ChangePasswordAtLogon $true | Require change | Yes |
| New-ADOrganizationalUnit | Create OU | Yes |
| New-ADGroup | Create group | Yes |
| Add-ADGroupMember | Grant membership | Yes |
| Get-ADGroupMember | Read membership | No |
| Move-ADObject | Move verified object | Yes |
| Import-Module GroupPolicy | Load cmdlets | No directory write |
| Get-GPO | Inspect GPO | No |
| Copy-GPO | Create independent copy | Yes |
| gpmc.msc | Open management console | No by itself |
| New-GPLink | Link GPO to target | Yes |
| Get-GPInheritance | Inspect links | No |
| Get-GPOReport | Generate saved configuration report | Local output only |
| Invoke-Item | Open local report | No AD write |
| Get-GPRegistryValue | Read saved policy values | No |

## Readback example

```powershell
$TeamOU = "OU=Defensive Operations,OU=IT,OU=Headquarters,OU=Employees,DC=example,DC=test"
$GPO = "Defensive Operations Policy"
Get-ADUser -Filter * -SearchBase $TeamOU -Properties pwdLastSet,PasswordNeverExpires |
    Select-Object Name,Enabled,pwdLastSet,PasswordNeverExpires | Format-List
Get-GPO -Name $GPO | Select-Object DisplayName,GpoStatus | Format-List
Get-GPInheritance -Target $TeamOU |
    Select-Object -ExpandProperty InheritedGpoLinks |
    Format-Table DisplayName,Enabled,Enforced,Order
Get-GPRegistryValue -Name $GPO -Key "HKCU\Software\Policies\Microsoft\Windows\System" -ValueName DisableCMD
Get-GPRegistryValue -Name $GPO -Key "HKCU\Software\Policies\Microsoft\Windows\PowerShell"
Get-GPRegistryValue -Name $GPO -Key "HKLM\Software\Policies\Microsoft\Windows\RemovableStorageDevices" -ValueName Deny_All
```

Use -ErrorAction Stop for controlled writes; inspect results before advancing. Use -WhatIf where supported. Explicit formatting prevents columns disappearing when multiple object types are emitted in one console pipeline. Saved policy and applied policy are different.
