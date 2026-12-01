# 10 — Active Directory Groups

Module 10 | Section 10/16 | December 1, 2026 | Three questions; 60 displayed XP, acceptance pending.

[Module index](README.md) · [Scope guide](Guides/AD-Group-Scopes-and-Conversion.md) · [Nesting and authorization](Guides/AD-Nested-Groups-and-Authorization.md) · [Default groups](Guides/AD-Built-in-Groups-and-Attributes.md) · [Commands](Tools/10-AD-Group-Inspection.md) · [Offline explorer](Assets/10-AD-Groups-Interactive.html)

Groups simplify management of user, computer and other eligible directory-object memberships. Excessive direct or indirect rights create risk. Audit membership, group scope, delegated rights and actual business need.

![Original group learning atlas](Assets/10-AD-Groups.svg)

## Categories, scopes and conversion
Group category describes purpose: security groups support assigning rights and resource ACL permissions; distribution groups support messaging and are not security-enabled for discretionary authorization. A mail-enabled security group can also distribute email. Group scope describes allowed members and where the security group can grant permissions.

| Scope | Eligible members (simplified native-mode model) | Resource authorization scope | Eligible parent groups |
|---|---|---|---|
| Domain Local | Accounts and eligible global/universal groups from trusted domains; domain local groups from own domain | Resources in own domain | Same-domain domain local groups |
| Global | Accounts and global groups from own domain | Own domain and eligible trusting domains | Eligible global (same domain), universal, domain local groups |
| Universal | Accounts, global and universal groups from forest domains | Forest-wide and eligible trusting domains | Eligible universal or domain local groups |

Universal-group objects and membership information are represented in the Global Catalog; global and domain local group objects can also have partial GC replicas, but their membership is not replicated to every GC in the same manner. Organizing frequently changing accounts in global groups and using stable global-group references in universal groups reduces forest-wide membership churn. Replication is topology-dependent, not necessarily a full database copy.

| From | To | Required membership constraints |
|---|---|---|
| Global | Universal | Not a member of another global group |
| Domain Local | Universal | No domain local group members or external-forest FSP members |
| Universal | Global | No universal group members; accounts/global groups from own domain only |
| Universal | Domain Local | Not a member of a universal group or a domain local group in another domain |

The course says Universal to Domain Local has no restrictions; Microsoft documents the parent-membership restrictions above. The expected answer to whether conversion is possible remains Yes. Global ↔ Domain Local requires an intermediate Universal conversion and satisfaction of both steps. Native-mode conversion between security/distribution is possible, but converting away from security can invalidate ACL-based authorization. Verify membership, resource usage, replication and session effects before an approved change. Builtin Local is a special fixed scope; do not treat it as a freely convertible custom domain local group.

## Built-in and custom groups
The course's scope listing (historical sample, not live output):
- DomainLocal as reported: Administrators, Users, Guests, Print Operators, Backup Operators, Replicator, Remote Desktop Users, Network Configuration Operators, Distributed COM Users, IIS_IUSRS, Cryptographic Operators, Event Log Readers, Certificate Service DCOM Access, RDS Remote Access Servers, RDS Endpoint Servers, RDS Management Servers, Hyper-V Administrators, Access Control Assistance Operators, Remote Management Users, Storage Replica Administrators, Cert Publishers.
- Global: Domain Computers, Domain Controllers, Domain Admins, Domain Users, Domain Guests.
- Universal: Schema Admins, Enterprise Admins (forest root, modern native-mode context).

Microsoft distinguishes Builtin Local groups in CN=Builtin from ordinary Domain Local groups. PowerShell may report both as DomainLocal. Domain Admins is a default global group, not a Builtin container group. Built-in groups can have eligible group members; the course's blanket users-only statement is inaccurate (Domain Admins is a default member of Administrators). Built-in membership and permitted nesting are subject to scope and special rules. Exchange installation may create additional privileged groups; audit service-related rights and changes. No changes to groups or services performed.

## OUs, group membership and least privilege
OUs organize objects, enable policy links and delegated administration. Security groups represent membership for resource access and assigned rights. A group can be stored in an OU, but adding a user to a group does not relocate the user's object. Fifty employees needing a share can be managed by one resource-access group rather than fifty separate ACL entries. Group membership changes may need a refreshed token/session, and other access grants can remain after removal.

AGDLP: Accounts → Global group → Domain Local group → Permissions. AGUDLP adds a Universal layer for multi-domain aggregation. These are design patterns, not automatic privilege grants. Fictional example: employees in CORP join Finance global group, which is a member of resource-domain FinanceRead domain local group; the file share and NTFS ACLs grant read access to FinanceRead. Verify each scope, trust, ACL and effective access.

The source's DCorner → Help Desk → Helpdesk Level 1 → Tier 1 Admins graph describes inherited group membership plus a separate delegated write relationship over a privileged group. A GenericWrite edge is not itself group membership, and does not prove an actual privilege escalation occurred. Review who can modify privileged membership, remove unneeded delegation after approval, and confirm intended access. BloodHound can help visualize indirect relationships; graph paths are hypotheses for authorized validation. No collection, group manipulation, exploitation or live testing performed.

## Group attributes
| Attribute | Meaning |
|---|---|
| cn | Common name |
| member | Direct member object references |
| groupType | Integer flags for category and scope |
| memberOf | Direct parent group references; not recursive; primary group is a separate relationship |
| objectSid | Security identifier |

groupType uses flags (global 0x2, domain local 0x4, universal 0x8, security-enabled 0x80000000); Builtin uses additional flags. The security bit can make the signed integer negative. member and memberOf represent linked references, not directory containment. memberOf is not a complete transitive authorization report.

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

## Questions and Answers
All three source-supported answers supplied privately, 60 displayed XP. Acceptance not verified. Independent review: security-enabled groups support resource authorization; global membership is scoped to its own domain; universal to domain local conversion is possible under applicable constraints. Public notes contain independent explanations rather than copied course assessment prompts because publication eligibility remains unverified. Next: submit answers, Mark Complete & Next, Section 11 (Rights and Privileges).

## References
- [Microsoft security groups and scopes](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Microsoft group conversion constraints](https://learn.microsoft.com/en-us/windows/win32/ad/changing-a-groupampaposs-scope-or-type)
- [Microsoft group objects and attributes](https://learn.microsoft.com/en-us/windows/win32/ad/group-objects)
- [Microsoft nesting rules](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-authsod/d3ca79c3-0386-42f8-979b-4376977dcd5e)
- [Microsoft groupType flags](https://learn.microsoft.com/en-us/windows/win32/adschema/a-grouptype)
- [Microsoft Get-ADPrincipalGroupMembership](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adprincipalgroupmembership)
Selected Microsoft documentation retrieved December 1, 2026. Primary material: learner-supplied HTB Section 10.
