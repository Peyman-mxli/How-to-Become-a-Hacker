# Group inspection commands

[Lesson](../10-Active-Directory-Groups.md)

## Optional read-only PowerShell reference
For authorized domain-connected Windows environments with AD module and sufficient rights. No command execution required.
~~~powershell
Get-ADGroup -Filter * | Select-Object SamAccountName,GroupScope,GroupCategory
Get-ADGroup -Identity 'ExampleFinance' -Properties member,memberOf,groupType |
    Select-Object Name,GroupScope,GroupCategory,member,memberOf,groupType,SID
Get-ADGroupMember -Identity 'ExampleFinance' | Select-Object Name,ObjectClass
Get-ADGroupMember -Identity 'ExampleFinance' -Recursive | Select-Object Name,ObjectClass
Get-ADPrincipalGroupMembership -Identity 'ExampleUser' | Select-Object Name,GroupScope
~~~
Example names are fictional. -Filter * matches visible entries in query scope; -Identity selects a named group or principal; -Properties requests extra fields; -Recursive returns terminal members, not the full graph. Principal-group lookup requires a GC. None of these alone proves effective resource access. Keep live directory data private. No install or modifications.

## References
- [Microsoft security groups and scopes](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Microsoft group conversion constraints](https://learn.microsoft.com/en-us/windows/win32/ad/changing-a-groupampaposs-scope-or-type)
- [Microsoft group objects and attributes](https://learn.microsoft.com/en-us/windows/win32/ad/group-objects)
- [Microsoft nesting rules](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-authsod/d3ca79c3-0386-42f8-979b-4376977dcd5e)
- [Microsoft groupType flags](https://learn.microsoft.com/en-us/windows/win32/adschema/a-grouptype)
- [Microsoft Get-ADPrincipalGroupMembership](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adprincipalgroupmembership)
Selected Microsoft documentation retrieved December 1, 2026. Primary material: learner-supplied HTB Section 10.