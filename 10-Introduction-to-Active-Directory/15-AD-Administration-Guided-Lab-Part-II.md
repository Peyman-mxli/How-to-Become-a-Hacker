# 15 — AD Administration: Guided Lab Part II

December 1, 2026 | Authorized practical learning record

[Module index](README.md) · [Part I](14-AD-Administration-Guided-Lab-Part-I.md) · [Official course](https://academy.hackthebox.com/course/preview/introduction-to-active-directory)

## Objective and scope

I joined an authorized Windows workstation to an Active Directory domain and moved its computer object to the intended departmental OU. I verified the result and recovered from a target reset. These are independent notes using fictional domain/object identifiers, not a reproduction of the assessment or live target information. All write operations require explicit administrative authorization.

## 1. Connect and establish the baseline

The assigned lab provided a Windows 10 workstation and a domain controller. I reused my Ubuntu WSL2, VPN and FreeRDP setup. Initial authentication was with the workstation's local imaging account, not a domain account.

Illustrative terminal command (replace placeholders with the current authorized host and local account; enter the password interactively):

```bash
xfreerdp3 /v:<LAB_HOST> /d:<LOCAL_COMPUTER> /u:<LOCAL_USER> /cert:tofu /dynamic-resolution
```

For the original isolated lab I used certificate validation bypass; this should not be used for real administrative connections. Verify the certificate/fingerprint through a trusted channel where possible. My preferred login instructions list domain, username and password in that order; secrets are never published.

From elevated Windows PowerShell:

```powershell
whoami
hostname
Get-CimInstance Win32_ComputerSystem |
    Select-Object Name,Domain,PartOfDomain
```

Observed: local user, intended computer name, WORKGROUP, PartOfDomain=False. The warning about missing default AD Web Services was consistent with the workgroup context; it did not prove the DC itself was offline.

## 2. Verify domain discovery before joining

```powershell
Resolve-DnsName example.test
nltest /dsgetdc:example.test
```

The first DNS query in my live exercise contained an accidental closing bracket and failed with DNS_ERROR_INVALID_NAME_CHAR. I did not interpret that typo as DNS failure. The domain locator succeeded and returned a writable DC with LDAP, KDC, DNS and GC flags and the expected domain and forest. The separate corrected Resolve-DnsName command was not evidenced; the successful DC discovery was.

## 3. Join and restart

```powershell
Add-Computer -DomainName "example.test" `
    -Credential "EXAMPLE\join-admin" `
    -PassThru -Verbose -ErrorAction Stop
```

Enter authorized domain credentials in the prompt. My first join returned HasSucceeded=True and a restart-required warning. I deliberately separated the restart from the join to observe the successful result before RDP disconnected.

```powershell
Restart-Computer
```

The initial reconnect returned Connection refused [111] on TCP 3389. This was before authentication. Once RDP responded again, I reconnected using the workstation's local account and verified:

```powershell
Get-CimInstance Win32_ComputerSystem |
    Format-List Name,Domain,PartOfDomain
```

Observed: intended domain and PartOfDomain=True after restart.

## 4. Inspect the computer object and destination

A local administrator is not automatically a domain administrator. The default AD drive reported rejected credentials after the join because the local session did not provide a suitable domain identity. I used an explicit domain credential and DC rather than changing unrelated security settings.

```powershell
$Credential = Get-Credential "EXAMPLE\join-admin"
$DC = "dc01.example.test"
Get-ADComputer -Identity "TRAINING-W10" `
    -Server $DC -Credential $Credential `
    -Properties CanonicalName,IPv4Address |
    Format-List Name,CanonicalName,DistinguishedName,IPv4Address
Get-ADOrganizationalUnit -Filter 'Name -eq "Defensive Operations"' `
    -Server $DC -Credential $Credential |
    Format-List Name,DistinguishedName
```

Actual first-instance evidence: computer found in the default CN=Computers container, internal IPv4 returned; department OU search produced no results. CN=Computers is a container, not an OU. The IT parent OU was found and its DN verified. This showed that the prior lab's department OU was not present in this environment.

## 5. Recover from transport failure and instance replacement

The RDP session later failed with transport timeout. I accidentally pasted Windows PowerShell commands into Ubuntu Bash, producing command-not-found errors and a continuation prompt. No OU creation was executed by that attempt. Ctrl+C cleared the continuation prompt. The subsequent connection returned No route to host [113], again before authentication.

Suggested diagnostics, not claimed executed:

```bash
ip -br addr show tun0
ip route get <CURRENT_LAB_HOST>
nc -zv -w 5 <CURRENT_LAB_HOST> 3389
```

I inspected the Academy page and observed the target spawning state followed by a new workstation address and DC address. I used the newly assigned address, not the old one. Even a reused IP does not establish instance continuity. The replacement workstation was confirmed WORKGROUP / PartOfDomain=False; DC locator still succeeded. This justified repeating the join.

```powershell
Add-Computer -DomainName "example.test" `
    -Credential "EXAMPLE\join-admin" `
    -PassThru -Verbose -ErrorAction Stop -Restart
```

After reconnecting to the replacement workstation, I verified PartOfDomain=True and the intended domain. The second join/restart was confirmed by post-reconnect membership evidence, not a separately captured HasSucceeded line. I obtained fresh explicit domain credentials and rechecked the OU; it was still absent.

![Independent domain join and recovery diagram](Assets/15-AD-Domain-Join.svg)

## 6. Create the missing OU and move the workstation

```powershell
$ITOU = "OU=IT,OU=Headquarters,OU=Employees,DC=example,DC=test"
Get-ADOrganizationalUnit -Identity $ITOU -Server $DC `
    -Credential $Credential -ErrorAction Stop
New-ADOrganizationalUnit -Name "Defensive Operations" -Path $ITOU `
    -Server $DC -Credential $Credential `
    -ProtectedFromAccidentalDeletion $true -PassThru -ErrorAction Stop |
    Format-List Name,DistinguishedName
$TeamOU = "OU=Defensive Operations,$ITOU"
$Computer = Get-ADComputer -Identity "TRAINING-W10" `
    -Server $DC -Credential $Credential -ErrorAction Stop
Move-ADObject -Identity $Computer.DistinguishedName -TargetPath $TeamOU `
    -Server $DC -Credential $Credential -ErrorAction Stop
Get-ADComputer -Identity "TRAINING-W10" -Server $DC `
    -Credential $Credential -Properties CanonicalName |
    Format-List Name,CanonicalName,DistinguishedName
```

I verified the actual parent, created the missing protected child OU, moved the exact computer object, and independently read back both its canonical name and DN. The intended destination was confirmed. I did not recreate users, security groups or unrelated policies.

## 7. Final verification

```powershell
Test-ComputerSecureChannel -Verbose
Get-ADOrganizationalUnit -Identity $TeamOU -Server $DC `
    -Credential $Credential -Properties LinkedGroupPolicyObjects |
    Format-List Name,DistinguishedName,LinkedGroupPolicyObjects
Test-ComputerSecureChannel
```

The final plain-text result was True, confirming a working machine secure channel at the time of the test. The OU returned LinkedGroupPolicyObjects={} in the screenshot. This establishes no direct GPO link on that OU, not an absence of inherited policies. The Part I GPO's existence elsewhere was not checked and no resultant-policy or behavioral test was performed. I did not recreate the GPO because the supplied Part II task was to join and move the computer.

A Windows News and Interests feed showed an unrelated internet loading warning over PowerShell. I dismissed it and reran the secure channel check. No browser or network security settings were changed.

## 8. Alternative methods covered in the lesson

The supplied material describes a GUI join through System Properties > Computer Name > Change > Domain, then authorized credential entry and restart. AD Users and Computers can move the computer object by selecting Move and the verified destination OU. It also introduces remote Add-Computer with local and domain credentials. I used the local PowerShell join and Move-ADObject route, not these GUI or remote alternatives. The join cmdlet's -OUPath option is another design choice when staging is approved; I intentionally used the join-then-move workflow to practice both operations. No computer removal was executed.

## Evidence summary

| Item | Result |
|---|---|
| Local account and workgroup baseline | Observed |
| DC discovery | Successful |
| First join | HasSucceeded=True |
| First restart and membership | Observed |
| First computer location | Default Computers container |
| First OU search | No result |
| RDP interruption / Bash mistake / new instance | Observed |
| Replacement baseline | WORKGROUP / False |
| Second join and membership | Verified after restart |
| Parent and recreated child OU | Observed |
| Move and final canonical name/DN | Verified |
| Secure channel | True |
| Direct OU GPO links | Empty |
| Effective Part I policy enforcement | Not tested |
| Platform acceptance and XP | Pending |

All required practical join-and-move objectives were achieved. No assistant-run lab actions, new installations, project modifications or credential disclosures to the repository.

## Supplemental references

- [Domain join and object placement](Guides/AD-Lab-Domain-Join-and-Placement.md)
- [Troubleshooting and evidence](Guides/AD-Lab-Connectivity-and-Recovery.md)
- [PowerShell command reference](Tools/15-AD-Domain-Join-Commands.md)
- [Offline interactive review](Assets/15-AD-Domain-Join-Interactive.html)
- [Microsoft Add-Computer](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/add-computer)
- [Microsoft Test-ComputerSecureChannel](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/test-computersecurechannel)
- [Microsoft Move-ADObject](https://learn.microsoft.com/en-us/powershell/module/activedirectory/move-adobject)

## Questions and Answers

Independent review (not copied Academy questions):

1. What confirms membership after restart? The intended Domain and PartOfDomain=True.
2. What confirms the machine trust is functional? Test-ComputerSecureChannel=True at the time of testing.
3. Does a computer move change its hostname? No; it changes the directory object's distinguished name.
4. Does an OU with no direct links have no policies? No; domain, site and parent links may still apply.
5. Is a fresh instance guaranteed to retain earlier work? No. Verify baseline and read back before repeating changes.

The completion response for the one required question (+20 displayed XP) was supplied privately. Exact course assessment material, temporary addresses, credentials and original screenshots are omitted because publication eligibility remains unverified. Assessment acceptance has not yet been shown.
