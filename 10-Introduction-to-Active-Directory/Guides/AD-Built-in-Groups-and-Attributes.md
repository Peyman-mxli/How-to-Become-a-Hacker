# Built-in groups and attributes

[Lesson](../10-Active-Directory-Groups.md)

## Built-in and custom groups
The course's scope listing (historical sample, not live output):
- DomainLocal as reported: Administrators, Users, Guests, Print Operators, Backup Operators, Replicator, Remote Desktop Users, Network Configuration Operators, Distributed COM Users, IIS_IUSRS, Cryptographic Operators, Event Log Readers, Certificate Service DCOM Access, RDS Remote Access Servers, RDS Endpoint Servers, RDS Management Servers, Hyper-V Administrators, Access Control Assistance Operators, Remote Management Users, Storage Replica Administrators, Cert Publishers.
- Global: Domain Computers, Domain Controllers, Domain Admins, Domain Users, Domain Guests.
- Universal: Schema Admins, Enterprise Admins (forest root, modern native-mode context).

Microsoft distinguishes Builtin Local groups in CN=Builtin from ordinary Domain Local groups. PowerShell may report both as DomainLocal. Domain Admins is a default global group, not a Builtin container group. Built-in groups can have eligible group members; the course's blanket users-only statement is inaccurate (Domain Admins is a default member of Administrators). Built-in membership and permitted nesting are subject to scope and special rules. Exchange installation may create additional privileged groups; audit service-related rights and changes. No changes to groups or services performed.

## Group attributes
| Attribute | Meaning |
|---|---|
| cn | Common name |
| member | Direct member object references |
| groupType | Integer flags for category and scope |
| memberOf | Direct parent group references; not recursive; primary group is a separate relationship |
| objectSid | Security identifier |

groupType uses flags (global 0x2, domain local 0x4, universal 0x8, security-enabled 0x80000000); Builtin uses additional flags. The security bit can make the signed integer negative. member and memberOf represent linked references, not directory containment. memberOf is not a complete transitive authorization report.

## References
- [Microsoft security groups and scopes](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Microsoft group conversion constraints](https://learn.microsoft.com/en-us/windows/win32/ad/changing-a-groupampaposs-scope-or-type)
- [Microsoft group objects and attributes](https://learn.microsoft.com/en-us/windows/win32/ad/group-objects)
- [Microsoft nesting rules](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-authsod/d3ca79c3-0386-42f8-979b-4376977dcd5e)
- [Microsoft groupType flags](https://learn.microsoft.com/en-us/windows/win32/adschema/a-grouptype)
- [Microsoft Get-ADPrincipalGroupMembership](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adprincipalgroupmembership)
Selected Microsoft documentation retrieved December 1, 2026. Primary material: learner-supplied HTB Section 10.