# 03 — Active Directory Structure

Module 10 | Section 3/16 | December 1, 2026 | Three mandatory questions, 60 XP displayed; acceptance pending.

[Module index](README.md) · [Logical model guide](Guides/AD-Logical-Structure.md) · [Trust guide](Guides/AD-Trust-Scope-and-Direction.md) · [Read-only commands](Tools/03-AD-Structure-Inspection.md) · [Offline explorer](Assets/03-AD-Structure-Interactive.html)

## Directory architecture

AD DS is a distributed hierarchical directory for Windows environments. It centralizes users, computers, groups, devices, servers, workstations, shares, policies and trusts. Authentication establishes identity; authorization determines permitted resource access. Directory records can identify resources without storing their contents. AD DS protects credential data; ordinary users cannot read all passwords or secrets. Writable DCs replicate permitted changes; AD is not inherently read-only.

![Original diagrams](Assets/03-AD-Structure.svg)

The supplied lesson emphasizes that authenticated standard users can inspect many directory objects. Actual visibility depends on ACLs, attributes, and configuration, not a blanket right to every record. Relevant categories from the lesson:

| Category | What it represents |
|---|---|
| Domain computers | Computer account records |
| Domain users | User account records |
| Domain group information | Group identities and membership |
| Organizational units | Logical object organization and delegation |
| Default Domain Policy | Domain-linked Group Policy object |
| Functional domain levels | Supported domain capabilities and compatibility |
| Password policy | Password and related account policy |
| GPOs | Centralized configuration objects |
| Domain trusts | Authentication relationships |
| ACLs | Object authorization rules |

Directory visibility can support legitimate discovery and auditing, but misconfiguration can expose valuable resources to unauthorized access. Protect credentials, enforce least privilege, review ACLs and trusts, and monitor changes. This lesson does not require enumeration of any live target.

## Forest, tree, domain, OU and objects

| Component | Role |
|---|---|
| Forest | One or more domains with shared schema, configuration and global catalog; intended security boundary |
| Tree | One or more domains in a contiguous DNS namespace |
| Domain | Directory partition and identity administration scope |
| Child domain | Domain below a parent in a contiguous namespace |
| Tree-root domain | Root of a separate DNS namespace tree inside the same forest |
| OU | Organizational unit for grouping objects, delegation and Group Policy scope |
| Container | Directory object that can contain other objects; not all containers are OUs |
| Object | Directory representation of a user, computer, group or other entity |
| DC | Server providing AD DS services and hosting directory partitions |

Logical architecture is independent of the physical sites, subnets and servers. Domains in one forest normally have automatic two-way transitive trusts. Adding domains does not create independent forest security boundaries. Root domain means first domain created in the forest. Multiple trees can coexist within a forest.

Illustrative structure from the supplied scenario, redrawn independently:

~~~text
INLANEFREIGHT.LOCAL (forest root domain)
|-- ADMIN.INLANEFREIGHT.LOCAL (child domain)
|   |-- GPOs (domain policy objects, not literal folder placement)
|   +-- EMPLOYEES (OU)
|       |-- COMPUTERS (custom OU)
|       |   +-- FILE01 (computer)
|       |-- GROUPS (custom OU)
|       |   +-- HQ Staff (group)
|       +-- USERS (custom OU)
|           +-- barbara.jones (user)
|-- CORP.INLANEFREIGHT.LOCAL (child domain)
+-- DEV.INLANEFREIGHT.LOCAL (child domain)
~~~

The example's contiguous namespace indicates child domains, not separate tree roots. A second tree root could be example.net in the same forest (fictional supplemental example). The source's GPOs label is conceptual; GPO directory components and SYSVOL content are separate, and links are applied to sites, domains or OUs. Groups and OUs are not interchangeable: groups support authorization, OUs organize directory objects, delegation and policy. An OU is not a forest-like security boundary.

### Default containers versus OUs

Microsoft documents CN=Users and CN=Computers as default containers rather than OUs. OU=Domain Controllers is an OU. New custom OUs can be created and nested; Group Policy can be linked to OUs, but not ordinary CN containers directly. Domain-linked policies can still apply to eligible users/computers in those containers.

| Default location | Type |
|---|---|
| CN=Users | Container |
| CN=Computers | Container |
| CN=Builtin | Container |
| OU=Domain Controllers | OU |

Supplemental distinguished-name example, using the course's fictional hierarchy:

~~~text
CN=barbara.jones,OU=USERS,OU=EMPLOYEES,DC=admin,DC=inlanefreight,DC=local
~~~

CN is Common Name, OU Organizational Unit, DC Domain Component. The exact CN need not equal the logon name; this example assumes it does. GPO scope also depends on inheritance, security and WMI filtering and other applicable policy rules.

## Forests and trusts

A trust enables authentication relationships; it is not permission to every resource. One-way trust terminology: if resource domain A trusts account domain B, B identities can be authenticated for access to eligible resources in A, subject to configuration, authentication policies and ACLs. Trust direction and access direction must be distinguished. A bidirectional trust permits both directions under its conditions.

| Trust | Direction and scope |
|---|---|
| Parent-child | Automatic two-way transitive trust within one forest |
| Tree-root | Automatic two-way transitive trust between trees in one forest |
| External | Can be one-way or two-way; nontransitive between named partner domains |
| Forest | One-way or two-way, transitive across domains of the participating forests, subject to configuration; does not automatically extend to a third forest |

The course describes mergers/acquisitions: trusts may avoid duplicating accounts, but introduce identity governance and cross-boundary risks. Authentication reachability still depends on trust configuration, DNS, connectivity, selective authentication, SID filtering, and other applicable controls. Resource permissions are checked separately.

### The supplied two-forest scenario

Forest A:
- inlanefreight.local (root)
- corp.inlanefreight.local
- wh.corp.inlanefreight.local
- dev.inlanefreight.local
- admin.dev.inlanefreight.local

Forest B:
- freightlogistics.local (root)
- corp.freightlogistics.local
- dev.freightlogistics.local
- admin.dev.freightlogistics.local

A two-way nontransitive external trust links only the two forest root domains. Within each forest, the parent-child trusts are transitive. The external link does not automatically extend to child domains in the other forest. In particular, admin.dev.freightlogistics.local identities cannot authenticate to wh.corp.inlanefreight.local solely through that external trust. A suitable direct external trust between those child domains, or appropriately configured forest trust between the roots, could enable the authentication path; authorization remains a separate check. No trust is created in this lesson.

| Scenario | Authentication path in simplified model |
|---|---|
| Root A to Root B, bidirectional external trust | Available |
| Child B to child A, only root external trust | Not available via that trust |
| Child B to child A, bidirectional forest trust | Potentially available, subject to configuration |
| Trust path exists, ACL denies resource | Access denied |

Course figures (linked, not copied): [Forest A/B](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/74/ad_forests.png) and [Inlanefreight/Freightlogistics](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/74/ilflog2.png). Original asset models these examples.

## Optional command reference

No live lab is required. Only on an authorized domain-connected system with the ActiveDirectory PowerShell module and suitable permissions:

~~~powershell
Get-ADForest | Select-Object Name,RootDomain,Domains,ForestMode
Get-ADDomain | Select-Object DNSRoot,ParentDomain,DomainMode
Get-ADOrganizationalUnit -Filter * | Select-Object Name,DistinguishedName
Get-ADTrust -Filter * | Select-Object Source,Target,Direction,TrustType,ForestTransitive,DisallowTransivity
~~~

These commands are read-only. The AD module may be unavailable on a non-domain computer. Trust results are scoped to the queried directory; absence of a returned entry is not proof of absence across all domains. Do not install RSAT, join a domain, scan a network, modify GPOs or create a trust for this introductory section. No command was executed. Use the offline explorer to model the scenario instead.

## Project connection

For hypothetical UniTrack and ProTrack-MX enterprise deployments, separate central identities, organization/department grouping, application authorization roles and service permissions. A shared identity provider does not mean users should automatically receive access to every institution or academic record. No actual deployment or project modification.

## References

Microsoft documentation retrieved December 1, 2026:
- [AD logical model](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/understanding-the-active-directory-logical-model)
- [Default containers and OUs](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/delegating-administration-of-default-containers-and-ous)
- [OU design](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/Creating-an-Organizational-Unit-Design)
- [Windows authentication and trust concepts](https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/windows-authentication-concepts)
- [AD protocol trust attributes](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/e9a2d23c-c31e-4a6f-88a0-6646fdb51a3c)

Further reading (cmdlet links, not independently checked this session): [Get-ADForest](https://learn.microsoft.com/powershell/module/activedirectory/get-adforest), [Get-ADDomain](https://learn.microsoft.com/powershell/module/activedirectory/get-addomain), [Get-ADOrganizationalUnit](https://learn.microsoft.com/powershell/module/activedirectory/get-adorganizationalunit), [Get-ADTrust](https://learn.microsoft.com/powershell/module/activedirectory/get-adtrust).
[HTB course preview](https://academy.hackthebox.com/course/preview/introduction-to-active-directory) and [publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines) retrieved. Tier 0 eligibility not established by the preview. Preserve original independent learning material, not a verbatim assessment solution dump.

## Questions and Answers

Three mandatory questions worth 60 displayed XP were answered in private chat from the supplied source. Platform acceptance and earned XP pending. Original conceptual review below is independent educational material, not a copied HTB question list.

- What is the largest logical grouping in this model? A forest contains one or more domains.
- Why connect independently managed identity environments? Trust relationships permit conditional cross-domain authentication and reduce duplicate account management.
- What are the two complementary identity security functions? Authentication verifies identity and authorization evaluates allowed resource actions.

No mandatory practical lab. Next: submit answers, Mark Complete & Next, and provide Section 4.
