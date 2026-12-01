# 14 — AD Administration: Guided Lab Part I

December 1, 2026 | Introduction to Active Directory | Practical learning record

[Module index](README.md) · [Previous lesson](13-Examining-Group-Policy.md) · [Official course](https://academy.hackthebox.com/course/preview/introduction-to-active-directory)

## My objective and scope

I practiced administering an authorized, isolated Windows Server training domain: onboarding, offboarding, account-state inspection, organizational units, security groups, Group Policy duplication, targeted configuration and verification. I executed the commands in the assigned lab and inspected the results before advancing. This is my independent reconstruction with fictional example identities, a fictional domain and independently written explanations; the live endpoint, credentials, original screenshots, real lab identifiers and assessment prompt/answer are intentionally excluded. All examples assume explicit administrative authorization. Do not execute write or removal operations on a production domain merely to follow these notes.

## 1. Establish the administrative session (steps 1–4)

I reused the existing Academy VPN, Ubuntu WSL2 and FreeRDP 3 installation; no new installation was necessary. In the lab I connected via RDP, acknowledged the access policy, declined network discovery, opened Windows PowerShell as administrator and accepted the elevation prompt.

Illustrative RDP syntax (replace placeholders with your own assigned lab details; enter the password interactively):

```bash
xfreerdp3 /v:<AUTHORIZED_LAB_HOST> /u:<AUTHORIZED_LAB_ADMIN> /cert:tofu /dynamic-resolution
```

The original lab connection used certificate checking bypass for that isolated training instance; the example instead uses trust on first use. Verify the host fingerprint through a trusted channel when possible; do not bypass certificate validation in real environments.

```powershell
whoami
Import-Module ActiveDirectory
Get-ADDomain | Select-Object DNSRoot,NetBIOSName,DistinguishedName
Get-ADOrganizationalUnit -Filter 'Name -eq "IT"' |
    Select-Object Name,DistinguishedName
```

Observed: authorized domain administrator session, AD module loaded, domain identified and intended IT OU located. The exact distinguished name was used rather than assuming a folder path.

## 2. Onboard and verify three users (steps 5–6)

In my lab I created three enabled accounts using the first-initial/surname convention, configured the full name, display name, given name, surname, UPN and email, and required a password change at next sign-in. The secure PowerShell prompt did not expose the password. My original exercise used a shared temporary password; this is a training shortcut, not a production recommendation. The independent example below improves that by prompting for a unique password per person.

```powershell
$Domain = Get-ADDomain
$ITOU = "OU=IT,OU=Headquarters,OU=Employees,DC=example,DC=test"
# Verify this example path against the authorized environment before use.
Get-ADOrganizationalUnit -Identity $ITOU -ErrorAction Stop
$Users = @(
    @{First="Avery"; Last="Stone"; Login="a.stone"},
    @{First="Jordan"; Last="Reed"; Login="j.reed"},
    @{First="Morgan"; Last="Vale"; Login="m.vale"}
)
foreach ($User in $Users) {
    $FullName = "$($User.First) $($User.Last)"
    $Email = "$($User.Login)@$($Domain.DNSRoot)"
    $Password = Read-Host "Enter unique temporary password for $FullName" -AsSecureString
    New-ADUser -Name $FullName -GivenName $User.First -Surname $User.Last `
        -DisplayName $FullName -SamAccountName $User.Login `
        -UserPrincipalName $Email -EmailAddress $Email -Path $ITOU `
        -AccountPassword $Password -Enabled $true -ChangePasswordAtLogon $true `
        -ErrorAction Stop
    Write-Host "Created: $FullName"
}
"a.stone","j.reed","m.vale" | ForEach-Object {
    Get-ADUser -Identity $_ -Properties DisplayName,EmailAddress,PasswordLastSet,pwdLastSet |
        Select-Object Name,SamAccountName,DisplayName,EmailAddress,Enabled,PasswordLastSet,pwdLastSet |
        Format-List
}
```

Actual evidence, anonymized: three creation messages, three distinct usernames and email addresses, matching display names, Enabled=True, blank PasswordLastSet. A blank converted timestamp is consistent with a required change; raw pwdLastSet=0 is a stronger check (assuming password-never-expires is not set). Creation of all three users was observed. The final combined query did not render all raw attributes because PowerShell reused an earlier table layout.

## 3. Offboarding (steps 7–8)

I located the two specifically authorized former employee accounts by exact name and reviewed their usernames, disabled state and full distinguished names before removal. Both were already disabled. I confirmed each deletion separately, then queried the active directory again; no matching objects were returned.

```powershell
Get-ADUser -Filter {Name -eq "Casey Former" -or Name -eq "Riley Former"} |
    Select-Object Name,SamAccountName,Enabled,DistinguishedName |
    Format-List
# Only after validating identity, authorization, retention and recovery requirements:
Remove-ADUser -Identity "c.former" -WhatIf
Remove-ADUser -Identity "r.former" -WhatIf
# In the actual authorized exercise I used -Confirm:$true and answered Y for each.
Get-ADUser -Filter {SamAccountName -eq "c.former" -or SamAccountName -eq "r.former"}
```

No output from the last query confirmed absence from normal active-user search, not irreversible erasure or replication convergence across every DC. In production prefer disable/review/retain until formal deletion approval.

## 4. Account recovery (steps 9–10)

```powershell
Get-ADUser -Filter {Name -eq "Taylor Support"} -Properties LockedOut,PasswordLastSet |
    Select-Object Name,SamAccountName,Enabled,LockedOut,PasswordLastSet
Get-ADUser -Identity "t.support" -Properties LockedOut,pwdLastSet |
    Select-Object Name,Enabled,LockedOut,pwdLastSet
```

Observed in the real exercise: Enabled=True, LockedOut=False, pwdLastSet=0. No unlock, reset or password-state change was necessary or performed. I verified the intended state rather than making an unnecessary modification. For a different approved case where the state is not already correct, the relevant administrative cmdlets are Unlock-ADAccount and Set-ADUser -ChangePasswordAtLogon $true; first verify identity and account restrictions.

## 5. Department OU and group (steps 11–14)

```powershell
$Team = "Defensive Operations"
$TeamOU = "OU=$Team,$ITOU"
New-ADOrganizationalUnit -Name $Team -Path $ITOU `
    -ProtectedFromAccidentalDeletion $true -PassThru |
    Select-Object Name,DistinguishedName
New-ADGroup -Name $Team -SamAccountName $Team -GroupCategory Security `
    -GroupScope Global -Path $TeamOU -Description "Defensive Operations department" `
    -PassThru | Select-Object Name,GroupCategory,GroupScope,DistinguishedName
Add-ADGroupMember -Identity $Team -Members "a.stone","j.reed","m.vale" -ErrorAction Stop
Get-ADGroupMember -Identity $Team | Select-Object Name,SamAccountName,ObjectClass
"a.stone","j.reed","m.vale" | ForEach-Object {
    $User = Get-ADUser -Identity $_
    Move-ADObject -Identity $User.DistinguishedName -TargetPath $TeamOU -ErrorAction Stop
    Write-Host "Moved: $($User.Name)"
}
Get-ADUser -Filter * -SearchBase $TeamOU -SearchScope OneLevel |
    Select-Object Name,SamAccountName,Enabled
```

I verified creation of the child OU and Global Security group inside it, three direct group members, three move messages and all three enabled user accounts at the destination. Global scope was our chosen same-domain membership model. An OU is a directory container/delegation/policy boundary; a group is a security principal used for authorization. Membership does not move objects, and moving objects does not automatically grant permissions.

![Original lab workflow and policy scope diagram](Assets/14-AD-Administration-Lab.svg)

## 6. Duplicate the policy (steps 15–18)

```powershell
Import-Module GroupPolicy
$SourceGPO = "Corporate Sign-in Notice"
$TeamGPO = "Defensive Operations Policy"
Get-GPO -Name $SourceGPO |
    Select-Object DisplayName,Id,GpoStatus,CreationTime,ModificationTime
Copy-GPO -SourceName $SourceGPO -TargetName $TeamGPO -ErrorAction Stop
Get-GPO -Name $SourceGPO | Select-Object DisplayName,Id,GpoStatus
Get-GPO -Name $TeamGPO | Select-Object DisplayName,Id,GpoStatus
gpmc.msc
```

The existing banner policy was confirmed, copied, and both IDs were different. Both returned AllSettingsEnabled. The new policy initially had no links; Authenticated Users appeared under security filtering, WMI filter was none. I selected the new policy in Forest > Domains > domain > Group Policy Objects, right-clicked Edit, and confirmed the editor title before proceeding. The original policy was not modified.

## 7. Configure password policy (steps 19–24)

Path: Computer Configuration > Policies > Windows Settings > Security Settings > Account Policies > Password Policy.

| Setting | Initial | Selected and visually verified |
|---|---|---|
| Enforce password history | Not Defined | 24 |
| Maximum password age | Not Defined | 0 days |
| Minimum password age | Not Defined | 1 day |
| Minimum password length | Not Defined | 14 characters |
| Password must meet complexity requirements | Not Defined | Enabled |
| Store passwords using reversible encryption | Not Defined | Disabled |

I opened each property, selected Define this policy setting, supplied the value and saved with Apply/OK. When maximum age was set to 0 the editor suggested minimum age 30 days; I acknowledged the suggestion, then explicitly set it to 1 day and verified the final six settings in the list. These values were our selected example settings, not independently established course requirements or a universal password baseline. Zero means no automatic expiry; minimum age helps prevent password-history cycling. Reversible encryption is unsafe unless a specific legacy requirement is justified. OU-linked account policies apply to local accounts on applicable member computers; they are not a per-OU domain-user password policy. Fine-grained password policies can apply to users and global security groups. No such PSO was created or tested in this exercise.

## 8. Configure user-side policies (steps 25–27)

Path: User Configuration > Policies > Administrative Templates > System.

- Prevent access to the command prompt: Disabled; saved. This is a negatively phrased policy. The later registry inspection returned PolicyState=Delete for DisableCMD rather than DWORD 0; this records the policy's deletion instruction.
- Don't run specified Windows applications: inspected; Not Configured, left unchanged to avoid altering unrelated restrictions.

Path: User Configuration > Policies > Administrative Templates > Windows Components > Windows PowerShell > Turn on Script Execution.

I selected Enabled and Allow local scripts and remote signed scripts (RemoteSigned). This was our chosen script policy, not permission to launch PowerShell, and is not a security boundary. Computer-side execution policy takes precedence over user-side; AppLocker, WDAC and other effective controls may still prevent execution. Actual CMD and PowerShell use by the new users was not tested.

## 9. Preserve the banner and restrict storage (steps 28–29)

Path: Computer Configuration > Policies > Windows Settings > Security Settings > Local Policies > Security Options.

Both Interactive logon: Message text for users attempting to log on and Interactive logon: Message title for users attempting to log on were already defined by the copy. I inspected the existing corporate warning and title and left them unchanged.

Path: Computer Configuration > Policies > Administrative Templates > System > Removable Storage Access.

I selected All Removable Storage classes: Deny all access, Enabled, then Apply and OK. This is a computer-side restriction; it applies when a computer processes the policy. It is not the same as disabling all USB device classes or blocking every conceivable exfiltration channel.

## 10. Link and verify the policy (steps 30–33)

```powershell
New-GPLink -Name $TeamGPO -Target $TeamOU -LinkEnabled Yes -ErrorAction Stop
Get-GPInheritance -Target $TeamOU |
    Select-Object -ExpandProperty GpoLinks |
    Format-Table DisplayName,Enabled,Enforced,Order
Get-GPOReport -Name $TeamGPO -ReportType Html -Path "$env:TEMP\TeamPolicy.html"
Invoke-Item "$env:TEMP\TeamPolicy.html"
```

Observed link: Enabled=True, Enforced=False, Order=1, correct target OU. HTML report generated; Internet Explorer first-run and Enhanced Security Configuration blocked content/external navigation. I did not weaken browser security or add a trusted site; I used direct PowerShell registry queries instead.

```powershell
Get-GPRegistryValue -Name $TeamGPO -Key "HKCU\Software\Policies\Microsoft\Windows\System" -ValueName "DisableCMD"
Get-GPRegistryValue -Name $TeamGPO -Key "HKCU\Software\Policies\Microsoft\Windows\PowerShell"
Get-GPRegistryValue -Name $TeamGPO -Key "HKLM\Software\Policies\Microsoft\Windows\RemovableStorageDevices" -ValueName "Deny_All"
```

| Value | Observed policy state | Observed data |
|---|---|---|
| DisableCMD | Delete | Blank |
| EnableScripts | Set | DWORD 1 |
| ExecutionPolicy | Set | RemoteSigned |
| Deny_All | Set | DWORD 1 |

```powershell
Get-ADGroupMember -Identity $Team | Select-Object Name,SamAccountName
Get-ADUser -Filter * -SearchBase $TeamOU -Properties pwdLastSet |
    Select-Object Name,Enabled,pwdLastSet
Get-GPO -Name $TeamGPO | Select-Object DisplayName,GpoStatus
Get-GPInheritance -Target $TeamOU |
    Select-Object -ExpandProperty InheritedGpoLinks |
    Format-Table DisplayName,Enabled,Enforced,Order
```

I rechecked all three memberships and OU user names. The combined console output suppressed some columns and the GPO status row; earlier separate evidence confirmed enabled users and AllSettingsEnabled. Inheritance output showed six applicable links including the original enforced banner, the new enabled non-enforced link, and inherited security policies covering LM hash, removable media, guest access and default domain policy. The order values refer to link order at their own containers, not a universal ranking. No inherited policies were edited.

## 11. Evidence, boundaries and next steps

| Item | Evidence status |
|---|---|
| Remote session, identity, AD module/domain/OU | Observed |
| Three account creations and initial attributes | Observed |
| Two disabled accounts removed; no active search results | Observed |
| Existing support account unlocked, pwdLastSet=0 | Observed; no mutation |
| New protected OU, Global Security group, membership and moves | Observed |
| Independent GPO copy, original preserved | Observed distinct IDs and copy operation |
| Six password settings and existing banner | GUI evidence |
| CMD, script execution and removable media | GPO registry evidence |
| Correct enabled link, inherited policies | PowerShell evidence |
| Complete HTML report content | Not inspected; generated, browser blocked |
| Actual workstation enforcement, resultant policy | Not tested |
| Domain-user resultant password policy | Not tested |
| Separate DNS validation | Not performed |
| Platform acceptance and XP | Not yet confirmed |

Next: retain the authorized lab session if required; submit the privately supplied completion response, obtain platform confirmation, and read the actual next lesson. Part II will require verifying the intended computer's domain membership/OU and resultant policy under the right identity. Do not run gpupdate on the domain controller solely to test a workstation-targeted policy.

## Learning resources

- [Account lifecycle and directory design](Guides/AD-Lab-Account-Lifecycle.md)
- [Policy configuration and GUI procedure](Guides/AD-Lab-GPO-Configuration.md)
- [Verification and evidence practices](Guides/AD-Lab-Verification-and-Troubleshooting.md)
- [PowerShell reference](Tools/14-AD-Administration-Commands.md)
- [Offline interactive lab review](Assets/14-AD-Administration-Interactive.html) (download and open locally; no network or system changes)
- [Microsoft ActiveDirectory module](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)
- [Microsoft GroupPolicy module](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/)
- [PowerShell execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)

## Questions and Answers

Independent review, not the original Academy assessment:

1. Why verify an account before changing it? Identity and existing-state checks prevent unnecessary or incorrect changes.
2. What does an OU provide that a security group does not? Directory organization, delegated administration and GPO link scope; a security group represents authorization membership.
3. Does a copied GPO automatically apply? No. It needs an applicable link and appropriate filtering.
4. Does a saved GPO registry setting prove endpoint enforcement? No. Validate resultant policy and behavior on the intended user/computer.
5. Can an OU-linked password policy replace a fine-grained domain password policy? No.

The course completion response was supplied privately; one question worth 20 displayed XP. Exact assessment material is not reproduced because publication eligibility is unverified. Platform acceptance is pending.
