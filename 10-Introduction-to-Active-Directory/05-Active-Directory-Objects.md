# 05 — Active Directory Objects

Module 10 | Section 5/16 | December 1, 2026 | Three mandatory questions; 60 displayed XP, acceptance pending.

[Module index](README.md) · [Object classes](Guides/AD-Object-Classes-and-Identities.md) · [Groups and OU delegation](Guides/AD-Group-Membership-and-Delegation.md) · [Sites and foreign identities](Guides/AD-Sites-and-Foreign-Principals.md) · [Read-only commands](Tools/05-AD-Object-Inspection.md) · [Offline explorer](Assets/05-AD-Objects-Interactive.html)

## Introduction

The supplied lesson explains how directory objects represent people, machines, organizational structures and published resources. AD objects have objectGUID identifiers; security principals have security identifiers (SIDs). A resource that has its own access controls does not automatically become an identity that can authenticate or receive group rights. A published printer or folder is a directory record referring to an actual resource, not its physical contents. All examples are fictional, not actual discoveries.

![Original object architecture atlas](Assets/05-AD-Objects.svg)

| Object | Typical class or representation | Security principal? | Object GUID | Function and attributes |
|---|---|---|---|---|
| Users | user | Yes | Yes | Human or service identity; displayName, givenName, mail, manager, description, pwdLastSet, logon metadata |
| Contacts | contact | No | Yes | External contact information, not a logon account; givenName, sn, mail, telephoneNumber |
| Printers | printQueue | No | Yes | Published print queue reference; printer name, driver, port, location |
| Computers | computer | Yes | Yes | Domain-joined workstation or server identity; dNSHostName, operatingSystem, sAMAccountName |
| Shared folders | volume | No | Yes | Published share reference, e.g. UNC path; resource ACL is separate |
| Groups | group | Security groups | Yes | Membership links, groupType, description, member, memberOf |
| Organizational units | organizationalUnit | No | Yes | Directory location, delegation and policy scope |
| Domain | domainDNS | Not a logon identity | Yes | Domain partition and account policies; domain SID identifies issuing authority |
| Domain controllers | computer / server / nTDSDSA | Computer identity | Yes | AD DS server role represented by related directory records |
| Sites | site | No | Yes | Forest configuration topology, subnet mapping and replication |
| Built-in | builtinDomain | Not a logon identity | Yes | Default group container; groups within it have SIDs |
| Foreign security principals | foreignSecurityPrincipal | Represents foreign SID | Yes | Local placeholder for trusted external principal |

Course visual: [AD Objects illustration](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/74/adobjects.png), linked rather than copied.

## 1. Users

User accounts represent identities and normally contain a SID and GUID. The course treats them as leaf objects and gives an Exchange mailbox as another leaf example. This is a simplified logical teaching model, not a universal schema constraint. Display name, email, manager, address, description, last login and last password change are examples. LDAP names include displayName, givenName, sn, mail, manager, description, lastLogon, lastLogonTimestamp, pwdLastSet. lastLogon is DC-specific and not replicated, while lastLogonTimestamp is replicated but not a precise realtime login timestamp. Schema extensions affect available attributes, and empty attributes need not appear in query results. Course cites a source example of more than 800 possible attributes; this is an attributed illustrative claim, not a fixed or independently counted schema limit. A standard account can read many permitted objects; not all secrets or every resource. Protect personal information and avoid putting passwords into descriptions.

## 2. Contacts

Contact objects represent external people for address-book or communication purposes. They have GUIDs but no ordinary account SID or logon credentials. Examples: vendor and customer contacts. Common fields: givenName, sn, mail, telephoneNumber. They are directory objects with security descriptors even though they are not authenticating security principals. Do not confuse a contact with a guest user in a cloud identity system.

## 3. Printers

Published print queues use the printQueue class. Directory metadata may contain printer name, location, driver and port information. A printer object does not act as a security principal merely because a resource has an ACL. Print server/device and queue authorization remain separate from directory discovery. Keep driver and server configuration supported and review resource ACLs.

## 4. Computers

A domain-joined computer has its own account SID and GUID, usually a SAM name ending in a dollar sign, such as FILE01$. Domain controllers and member workstations are both represented by computer accounts. The course calls computers leaf objects and expects True for the introductory question. Microsoft documents exceptions: BitLocker recovery information can be a child object of a computer. Treat the course classification as a simplified model rather than a universal prohibition on child objects. No recovery information is accessed.

On a domain-joined member computer, LocalSystem is a powerful local identity. For network access, a LocalSystem service normally presents the machine's domain identity (for example INLANEFREIGHT\FILE01$). This does not automatically create domain administrator rights, nor does it guarantee identical access to a standard human user. Permissions, trust and authentication conditions determine access. Protect administrative sessions, patch endpoints and limit computer account access.

## 5. Shared folders

A published shared-folder object points to a share, not the files themselves. Example fictional UNC path: \\FILE01\CompanyData. The object's GUID identifies the directory entry; actual SMB and NTFS ACLs control file access. Public/guest access depends on server/client configuration and policy; Everyone does not automatically permit anonymous authentication. Authenticated users or computer accounts may be eligible if their identities are allowed. Effective network access requires both share and NTFS checks to permit the requested operation. Avoid broad access to confidential files. This builds on Windows Fundamentals Jim/HR assessment but no current lab change is required.

## 6. Groups

Groups are logical membership collections. Course calls them container objects in a conceptual sense. Technically group members are linked references (member attribute), not child objects in the LDAP naming tree. memberOf describes direct memberships and does not generally enumerate transitive membership. Security groups have authorization function; distribution groups are for distribution rather than ACL authorization. Group scope constrains permitted membership and use; global, domain local and universal scopes will be covered later.

Help desk example: 20 individual help desk users are members of a HelpDesk security group; approved membership in Remote Management Users on a jump host can grant relevant remote-management rights, subject to host policy and protocol. Membership alone does not guarantee access by every remote protocol. A nested group is a group that is a member of another. Indirect membership can result in unintended rights. Use role-based grouping, review direct and transitive memberships and validate resource ACLs. BloodHound graph analysis helps visualize relationships; it is not proof of compromise or effective permissions. No collection or tool execution.

Example independent grouping model: Employee -> HelpDesk global security group -> JumpHostAccess domain-local security group -> approved resource ACL. Illustrative only. Group member links do not move a user into the group's DN.

## 7. Organizational Units

OUs group objects and support scoped delegation and Group Policy. Example:
~~~text
DC=inlanefreight,DC=local
  OU=Employees
    OU=Marketing
    OU=HR
    OU=Finance
    OU=Help Desk
~~~
An administrator can delegate password reset, account creation/deletion, group membership management and GPO link administration with appropriate permissions. Rights depend on ACEs, object type, inheritance and protected accounts; a grant at Employees can affect eligible descendant users but is not automatically permission over every user in the company. The location of the help desk operator's own account does not automatically give delegated rights. Delegate to an approved security group on the target OU, not simply to every account stored there. Use narrow scope and test approved positive/negative cases. GPOs apply user/computer settings, not group objects directly; groups can affect policy security filtering.

Important correction to course example: OU-linked domain password-policy settings do not create distinct domain-account password policies for an OU. Use fine-grained password policies (Password Settings Objects) for eligible user accounts or global security groups; they cannot be applied directly to OUs. Local account policies on computers have a different scope. Password policy, service-account management and delegated reset rights are separate.

## 8. Domain

Domains contain directory objects, groups, OUs, domain policies and domain partition data. A domain can have multiple DCs hosting replicas; each DC may also hold shared forest partitions. A domain default password policy governs domain identities unless an applicable fine-grained policy supersedes it. GPO examples from the source: restrict cmd.exe or map network drives at logon. Application-control rules, not a single blocked executable, are needed for robust security. A domain is not necessarily a separate forest security boundary.

## 9. Domain controllers

DCs run AD DS, provide domain authentication services, directory data and replication. The source describes DCs as handling authentication requests. A domain may have multiple controllers and cached logon can occur when a DC is unavailable. A client or resource server evaluates its own access rights; not every file/resource access is a new DC authorization request. Kerberos and NTLM behavior differs. DCs are high-value infrastructure; restrict administration and protect backups. Related representations include computer object in domain partition and server/nTDSDSA (NTDS Settings) records in configuration partition.

## 10. Sites

Sites map IP subnets to logical network locations to optimize DC discovery and replication. Example HQ 192.0.2.0/24 and Branch 198.51.100.0/24 (documentation ranges only), connected by a site link. Site may contain DCs for multiple domains; domain can span multiple sites. Site links define costs and replication schedules. Sites are not OUs, domains or automatic security boundaries. Use accurate subnet mapping, monitor replication and test connectivity.

## 11. Built-in

CN=Builtin,DC=inlanefreight,DC=local is the default container for built-in domain-local groups, such as Administrators and Backup Operators. It is distinct from OU=Domain Controllers and CN=Users. Not all default groups reside in Builtin; Domain Admins normally resides in Users. The groups' rights matter; avoid adding principals unnecessarily. Builtin container is not an ordinary user/group logon identity.

## 12. Foreign Security Principals

FSP objects represent foreign security identities from trusted domains outside the forest, allowing membership references where scope and trust permit. An FSP placeholder carries the foreign SID and its own objectGUID; not a newly created local user with a password. In a typical cross-forest group-membership operation, AD creates the necessary placeholder automatically. The SID may be resolved to a name via trust and connectivity; unresolved SIDs may appear when resolution is unavailable. Example location:
~~~text
CN=ForeignSecurityPrincipals,DC=inlanefreight,DC=local
~~~
Fictional foreign user -> trust -> FSP SID reference -> local resource group -> resource ACL. Trust alone does not grant access. Review group scope, foreign membership, SID filtering, selective authentication and lifecycle; do not remove unknown entries without verifying business impact. No trust changes or group modifications.

## Read-only reference (not required)

On an authorized AD-connected system with ActiveDirectory PowerShell module and permission, inspect an approved example object and narrow membership. No installation, credential collection, network scan or live query performed.
~~~powershell
Get-ADUser -Identity 'ExampleUser' -Properties DisplayName,Mail |
    Select-Object Name,DisplayName,Mail,ObjectGUID,SID
Get-ADComputer -Identity 'FILE01' -Properties DNSHostName |
    Select-Object Name,DNSHostName,ObjectGUID,SID
Get-ADGroup -Identity 'HelpDesk' |
    Select-Object Name,GroupCategory,GroupScope,DistinguishedName
Get-ADGroupMember -Identity 'HelpDesk' |
    Select-Object Name,ObjectClass
Get-ADGroupMember -Identity 'HelpDesk' -Recursive |
    Select-Object Name,ObjectClass
Get-ADReplicationSite -Filter * | Select-Object Name
~~~
-Identity identifies a particular example object; replace fictional names only in authorized context. -Properties requests additional attributes; -Recursive expands nested groups to leaf members rather than preserving the graph or including every intermediate group. Results are not proof of effective access, and cross-forest resolution may fail. Avoid exporting real identities or addresses to public repo.

## Project comparison

Hypothetical UniTrack/ProTrack-MX: student and staff identities, groups for access roles, department containers for organization, resource-level authorization and scoped administrative delegation. An organizational unit should not automatically assign broad privileges. No actual project change.

## Sources

Primary material: learner-supplied HTB Section 5. Microsoft documentation retrieved December 1, 2026:
- [Group objects and linked membership](https://learn.microsoft.com/en-us/windows/win32/ad/group-objects)
- [Security groups and scope](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Security principals](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-principals)
- [Computer account network identity](https://learn.microsoft.com/en-us/entra/architecture/service-accounts-computer)
- [Fine-grained password policies](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies)
- [BitLocker recovery object clarification](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-recovery-guide-plan)
- [Foreign Security Principals container](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/5aa09c90-c5db-4e97-98d0-b7cdd6bc1bfe)
- [Replication concepts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts)
- [Site functions](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/site-functions)
- [Print queue schema](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adsc/53242a4e-120f-4169-978b-b2f43c684aa4)
- [Windows logon scenarios](https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/windows-logon-scenarios)

Course-supplied links for further reading (not all independently opened): [archived user attributes](https://web.archive.org/web/20220513190520/http://www.kouti.com/tables/userattributes.htm), [attribute count example](https://www.easy365manager.com/how-to-get-all-active-directory-user-object-attributes/), [group attributes](http://www.selfadsi.org/group-attributes.htm), [nested groups](https://docs.microsoft.com/en-us/windows/win32/ad/nesting-a-group-in-another-group), [historical BloodHound project](https://github.com/BloodHoundAD/BloodHound).

## Questions and Answers

All three required answers were supplied privately from the course; 60 displayed XP, acceptance unverified. Q1 reflects the simplified teaching model, with actual computer-child-object exception documented above. Public independent review: describe a typical endpoint object, distinguish OUs from authorization groups, explain the authentication role of a domain controller. Exact copied question/answer sheet excluded until course publication eligibility independently established. No practical task. Next: submit, Mark Complete & Next, supply Section 6.
