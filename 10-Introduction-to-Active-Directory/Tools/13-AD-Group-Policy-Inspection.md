# Group Policy inspection reference

[Lesson](../13-Examining-Group-Policy.md)

## Optional authorized inspection
On owned Windows or an approved lab:
~~~powershell
gpresult /r
gpresult /scope computer /r
gpresult /scope user /r
gpresult /h "$env:TEMP\GPResult.html"
Get-WinEvent -LogName 'Microsoft-Windows-GroupPolicy/Operational' -MaxEvents 10 |
    Select-Object TimeCreated,Id,LevelDisplayName
~~~
/r gives summary resultant policy, /scope chooses user or computer, /h writes a local report that may contain sensitive details. Event log access depends on permissions. Authorized domain administration with GroupPolicy module:
~~~powershell
Get-GPO -All | Select-Object DisplayName,Id,GpoStatus
Get-GPInheritance -Target 'OU=Computers,DC=corp,DC=example'
~~~
Names are fictional. gpupdate and gpupdate /force are reference commands that apply policy; not read-only, not executed or required. No installations, policy refresh or configuration changes.

## References
- [Microsoft Group Policy processing](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing)
- [Group Policy scope](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
- [GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Group Policy background refresh](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/policy/background-refresh-of-group-policy)
- [gpupdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate)
- [Loopback processing](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/loopback-processing-of-group-policy)
- [Fine-grained password policies](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies)
- [Modeling and results](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-modeling-results)
Course basis: learner-supplied HTB Section 13. Microsoft references checked December 1, 2026.