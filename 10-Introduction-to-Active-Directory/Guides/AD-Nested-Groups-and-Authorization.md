# Nested groups and authorization

[Lesson](../10-Active-Directory-Groups.md)

## OUs, group membership and least privilege
OUs organize objects, enable policy links and delegated administration. Security groups represent membership for resource access and assigned rights. A group can be stored in an OU, but adding a user to a group does not relocate the user's object. Fifty employees needing a share can be managed by one resource-access group rather than fifty separate ACL entries. Group membership changes may need a refreshed token/session, and other access grants can remain after removal.

AGDLP: Accounts → Global group → Domain Local group → Permissions. AGUDLP adds a Universal layer for multi-domain aggregation. These are design patterns, not automatic privilege grants. Fictional example: employees in CORP join Finance global group, which is a member of resource-domain FinanceRead domain local group; the file share and NTFS ACLs grant read access to FinanceRead. Verify each scope, trust, ACL and effective access.

The source's DCorner → Help Desk → Helpdesk Level 1 → Tier 1 Admins graph describes inherited group membership plus a separate delegated write relationship over a privileged group. A GenericWrite edge is not itself group membership, and does not prove an actual privilege escalation occurred. Review who can modify privileged membership, remove unneeded delegation after approval, and confirm intended access. BloodHound can help visualize indirect relationships; graph paths are hypotheses for authorized validation. No collection, group manipulation, exploitation or live testing performed.

## References
- [Microsoft security groups and scopes](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Microsoft group conversion constraints](https://learn.microsoft.com/en-us/windows/win32/ad/changing-a-groupampaposs-scope-or-type)
- [Microsoft group objects and attributes](https://learn.microsoft.com/en-us/windows/win32/ad/group-objects)
- [Microsoft nesting rules](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-authsod/d3ca79c3-0386-42f8-979b-4376977dcd5e)
- [Microsoft groupType flags](https://learn.microsoft.com/en-us/windows/win32/adschema/a-grouptype)
- [Microsoft Get-ADPrincipalGroupMembership](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adprincipalgroupmembership)
Selected Microsoft documentation retrieved December 1, 2026. Primary material: learner-supplied HTB Section 10.