# Domain join and placement command reference

[Lesson 15](../15-AD-Administration-Guided-Lab-Part-II.md)

| Tool | Purpose | Changes state? |
|---|---|---|
| xfreerdp3 | Connect to authorized RDP endpoint | Session only |
| whoami / hostname | Inspect identity | No |
| Get-CimInstance Win32_ComputerSystem | Domain membership | No |
| Resolve-DnsName | DNS lookup | No |
| nltest /dsgetdc:DOMAIN | DC locator | No directory write |
| Get-Credential | Interactive credential object | No directory write |
| Add-Computer | Join approved domain | Yes |
| Restart-Computer | Apply membership via restart | Yes, disrupts session |
| Get-ADComputer | Object identity/location | No |
| Get-ADOrganizationalUnit | Verify OU and links | No |
| New-ADOrganizationalUnit | Create approved destination | Yes |
| Move-ADObject | Move verified computer object | Yes |
| Test-ComputerSecureChannel | Check machine trust without -Repair | No trust repair |

Use the Windows PowerShell prompt for Windows commands and Ubuntu Bash for FreeRDP or network diagnostics. Use explicit -Server and -Credential for directory queries when the local session has no domain credentials. Read back the target DN after Move-ADObject. Keep authorization and rollback considerations in mind. Do not run secure-channel repair merely because an unrelated warning appears.

Optional future resultant-policy diagnostics: gpresult /r /scope computer in elevated client PowerShell and gpresult /h REPORT.html. These were not executed in this exercise. No direct link was present on the recreated OU; inherited links may still apply.
