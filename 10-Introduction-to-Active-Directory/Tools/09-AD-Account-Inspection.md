# Read-only account inspection

[Lesson](../09-User-and-Machine-Accounts.md)

## Optional read-only reference

Local Windows PowerShell, owned system only:
~~~powershell
whoami /user
whoami /groups
whoami /priv
Get-LocalUser | Select-Object Name,Enabled,SID
Get-CimInstance Win32_ComputerSystem |
    Select-Object Name,Domain,PartOfDomain
Get-CimInstance Win32_Service |
    Select-Object Name,StartName,State
~~~
The local account module may not be available on all platforms; a DC does not have an ordinary local SAM account inventory. Service listings show configured service identity, not an authentication secret. On an authorized domain-connected system with AD PowerShell module and rights, use a fictional example:
~~~powershell
Get-ADUser -Identity 'ExampleUser' |
    Select-Object DistinguishedName,Enabled,GivenName,Name,ObjectClass,ObjectGUID,SamAccountName,SID,Surname,UserPrincipalName
Get-ADComputer -Identity 'FILE01' |
    Select-Object Name,SamAccountName,ObjectGUID,SID
~~~
-Identity chooses one object, Select-Object limits fields. No actual queries, account changes, installations or network tests. Avoid posting real account identifiers or service inventory publicly.
