# Read-only object inspection references

[Lesson](../05-Active-Directory-Objects.md)

Optional, authorized domain-connected environment only; AD module and appropriate access required. Fictional identities:
~~~powershell
Get-ADUser -Identity 'ExampleUser' -Properties DisplayName,Mail |
    Select-Object Name,DisplayName,Mail,ObjectGUID,SID
Get-ADComputer -Identity 'FILE01' -Properties DNSHostName |
    Select-Object Name,DNSHostName,ObjectGUID,SID
Get-ADGroup -Identity 'HelpDesk' |
    Select-Object Name,GroupCategory,GroupScope,DistinguishedName
Get-ADGroupMember -Identity 'HelpDesk' | Select-Object Name,ObjectClass
Get-ADGroupMember -Identity 'HelpDesk' -Recursive | Select-Object Name,ObjectClass
Get-ADReplicationSite -Filter * | Select-Object Name
~~~
-Identity selects a named object; -Properties adds fields; Select-Object limits displayed columns; -Recursive expands groups to terminal members, not a full relationship graph. -Filter * site query matches visible site records. Do not publish real directory data. No execution, RSAT install, live scans or modification. No mandatory lab.
