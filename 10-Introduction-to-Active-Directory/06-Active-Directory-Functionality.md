# 06 — Active Directory Functionality

Module 10 | Section 6/16 | December 1, 2026 | Four mandatory questions; 80 displayed XP, acceptance not verified.

[Module index](README.md) · [FSMO operations](Guides/AD-FSMO-Operations-and-Time.md) · [Functional levels](Guides/AD-Functional-Level-Compatibility.md) · [Trust types](Guides/AD-Trust-Types-and-Authorization.md) · [Inspection reference](Tools/06-AD-Functionality-Inspection.md) · [Offline explorer](Assets/06-AD-Functionality-Interactive.html)

## 1. Flexible Single Master Operations

AD DS supports multimaster directory replication, while selected operations are coordinated by one role holder at the applicable forest or domain scope. The course's five roles are summarized below. Each new forest initially assigns all five to the first writable DC; a new domain adds three domain-specific assignments. Role ownership can subsequently be redistributed. For D domains, one forest has 2 + 3D assignments, not necessarily that many servers.

| Role | Scope | Responsibility | Example outage effect |
|---|---|---|---|
| Schema Master | Forest | Coordinates changes to the forest-wide schema; updates then replicate. | Schema modifications unavailable while owner unavailable. |
| Domain Naming Master | Forest | Coordinates additions/removals of domains and namespace references. | Domain additions/removals may be blocked. |
| Relative ID (RID) Master | Domain | Allocates nonoverlapping RID pools to writable DCs. | New security principal creation may fail after local pools run out. |
| PDC Emulator | Domain | Time hierarchy, password-change coordination, lockout processing and compatibility. | Time, recent-password and administrative functions can be impaired. |
| Infrastructure Master | Domain | Maintains cross-domain references to object SID and DN where needed. | Cross-domain reference updates may become stale in applicable configurations. |

![Original functionality diagrams](Assets/06-AD-Functionality.svg)

### SID construction and RID allocation
The domain SID is shared by principals created in the domain; the relative identifier distinguishes each issued security principal. Illustrative synthetic IDs (not live lab values):
~~~text
Domain SID: S-1-5-21-111111111-222222222-333333333
User A SID: S-1-5-21-111111111-222222222-333333333-1101
User B SID: S-1-5-21-111111111-222222222-333333333-1102
~~~
Writable DCs receive separate RID pools. A DC can create new principals using its existing allocation without contacting the RID Master for every creation. An outage affects future pool requests rather than instantly disabling all authentication.

### PDC Emulator and time
The domain PDC emulator coordinates domain time, password-change prioritization and certain lockout and failed-authentication checks. The forest-root PDC emulator is normally the top of the domain time hierarchy and should use an appropriate reliable time source. Other DCs authenticate users too. Group Policy editing commonly targets the PDC emulator by default, but GPOs do not reside exclusively on it. Clock consistency matters to Kerberos. No time changes required. 

### Infrastructure Master nuance
Cross-domain references include GUID, SID and DN as applicable. The Infrastructure Master maintains reference data; it is not a general DNS/SID name translation server. Unresolved ACL SIDs can have other causes such as deleted accounts or connectivity. In domains where every DC is a Global Catalog, placement is not significant; if AD Recycle Bin is enabled, each DC maintains applicable references and the role has no associated work for those updates. Avoid treating a role outage as a universal domain-wide authorization failure. No role transfer/seizure performed.

## 2. Domain and forest functional levels

DFL and FFL specify enabled directory capabilities and compatible domain-controller operating systems. They do not set the OS version of ordinary joined workstations or member servers. A domain level can exceed its forest level, but cannot be lower. Raising a level is a change-management operation, requiring inventory, compatible DCs, replication health, tested recovery and vendor guidance; do not assume rollback is generally available.

### Historical domain levels (course table, paraphrased)
The DC OS lists below are the historical lists supplied by the learner, not exhaustive or current lifecycle/compatibility guidance. Each level incorporates applicable earlier features. Windows Server prefix is implicit except Windows 2000.

| Domain functional level | Features introduced or highlighted by course | DC OS versions listed in course |
|---|---|---|
| Windows 2000 native | Universal groups, nesting, group conversion, SID history | 2000, 2003, 2008, 2008 R2 |
| Windows Server 2003 | Netdom management, lastLogonTimestamp, well-known container redirection, constrained delegation, selective authentication | 2003, 2008, 2008 R2, 2012, 2012 R2 |
| Windows Server 2008 | DFSR support, Kerberos AES-128/256, fine-grained password policies | 2008, 2008 R2, 2012, 2012 R2 |
| Windows Server 2008 R2 | Authentication mechanism assurance, standalone managed service accounts | 2008 R2, 2012, 2012 R2 |
| Windows Server 2012 | KDC claims, compound authentication and Kerberos armoring | 2012, 2012 R2 |
| Windows Server 2012 R2 | Protected Users protections, authentication policies and silos | 2012 R2 |
| Windows Server 2016 | New Kerberos and credential protection features for smart-card-required accounts | 2016, 2019 |

Standalone Managed Service Accounts are associated with Windows Server 2008 R2; group Managed Service Accounts are distinct and were introduced with Windows Server 2012. Fine-grained password policies target users/global security groups rather than OUs. AES support does not ensure every account uses only AES. Protected Users and authentication policies have conditions and dependencies; test compatibility. Smart-card-required account improvements at the 2016 level do not automatically require smart cards for all accounts.

### Historical forest levels (course table, paraphrased)
| Forest functional level (Windows Server) | Features highlighted |
|---|---|
| 2003 | Forest trusts, domain rename, support for introducing Windows Server 2008 RODCs under appropriate prerequisites |
| 2008 | New domains default to 2008 DFL; no additional forest-level features in source |
| 2008 R2 | AD Recycle Bin optional feature |
| 2012 | New domains default to 2012 DFL; no additional forest-level features in source |
| 2012 R2 | New domains default to 2012 R2 DFL; no additional forest-level features in source |
| 2016 | Privileged access management (PAM) with Microsoft Identity Manager |

Clarification: Windows Server 2008 introduced the RODC server role; 2003 forest functional level is associated with prerequisite compatibility for introducing RODCs, not a Windows Server 2003 RODC implementation. Recycle Bin is optional and must be enabled; it is not a replacement for independent backups.

## 3. Modern functional-level update (Microsoft Learn, checked December 1, 2026)

The course stops at Server 2016/2019. Server 2019 and 2022 did not add new functional levels. Server 2025 introduced a new functional level and optional 32 KB database-page capability. Microsoft's currently documented interoperability matrix for these three functional levels:

| DC operating system (Windows Server) | 2025 level | 2016 level | 2012 R2 level |
|---|---|---|---|
| 2025 | Yes | Yes | No |
| 2022 | No | Yes | Yes |
| 2019 | No | Yes | Yes |
| 2016 | No | Yes | Yes |
| 2012 R2 | No | No | Yes |

This matrix is technical compatibility, not a lifecycle/support entitlement statement or exhaustive historical matrix. Server 2019 promotion historically requires at least 2008 FFL and DFSR SYSVOL; for Server 2025 promotion in an existing environment, use at least 2016 functional level and review current prerequisites. No upgrade, migration or functional-level change executed.

## 4. Trust relationships

Trust enables conditional authentication across domain boundaries; it does not grant access to a resource automatically. Authorization is a separate check. Direction and transitivity are distinct. 

| Trust type | Direction and transitivity | Relationship |
|---|---|---|
| Parent-child | Automatic two-way transitive | Parent and child in same forest |
| Cross-link / shortcut | One-way or two-way; transitive within forest | Optimizes authentication between domains without traversing longer normal path |
| External | One-way or two-way; nontransitive | Specified domains in separate forests; SID filtering is relevant |
| Tree-root | Automatic two-way transitive | Forest root and additional tree root |
| Forest | One-way or two-way; forest-transitive | Forest roots; extends to participating domains, not a third forest automatically |

The supplied diagram names inlanefreight, corp.inlanefreight, wh.corp.inlanefreight, dev.inlanefreight, freightlogistics and shippinglanes. Original conceptual reconstruction: inlanefreight root -> corp and dev children; corp -> wh child. A shortcut between eligible domains within that forest optimizes authentication. An additional tree root can use freightlogistics namespace in one example; a separate forest can use shippinglanes namespace. External and forest trusts are distinct alternatives; the source's text does not specify every exact diagram endpoint, so the atlas uses explicitly illustrative relationships rather than claiming exact reconstruction.

### Direction and scope
If resource domain A trusts account domain B (A -> B denotes trusts), eligible users in B may authenticate to access A resources if additional conditions and ACLs permit. Access direction is opposite the trust arrow in that notation. Two-way trusts establish both directions. A transitive trust can extend eligible authentication paths; external nontransitive trust does not automatically extend to partners' children. Forest trust may reach domains within the two participating forests but does not automatically create a path into a third forest. SID filtering and selective authentication are relevant controls; evaluate configurations and permissions in context. Mergers and acquisitions can introduce unintended trust exposure; review identity and authorization governance. The course mentions cross-domain Kerberoasting as a risk; no exploitation procedure or live security testing in this lesson.

## 5. Optional read-only inspection

For an authorized domain-connected Windows system with the ActiveDirectory module, suitable permissions and connectivity:
~~~powershell
Get-ADForest | Select-Object Name,ForestMode,SchemaMaster,DomainNamingMaster
Get-ADDomain | Select-Object DNSRoot,DomainMode,RIDMaster,PDCEmulator,InfrastructureMaster
Get-ADDomainController -Filter * | Select-Object HostName,OperatingSystem,IsGlobalCatalog,IsReadOnly
Get-ADTrust -Filter * | Select-Object Source,Target,Direction,TrustType,ForestTransitive,DisallowTransivity
~~~
Local read-only Windows Time diagnostics:
~~~powershell
w32tm /query /source
w32tm /query /status
~~~
Outputs depend on machine role and configuration. No commands executed and no actual domain, trust or role owners discovered. See tool reference for scope. No VPN, install, domain join, FSMO transfer, trust creation or functional-level change required.

## 6. Professional application

Hypothetical UniTrack and ProTrack-MX analogy: central coordination for unique IDs, schema migration, consistent timestamps and role-based authorization across institutions. These are conceptual similarities, not AD integration or project modifications.

## References

Course source: learner-supplied HTB Section 6, Active Directory Functionality. Microsoft documentation checked December 1, 2026:
- [FSMO roles and operations](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles)
- [FSMO responsibilities](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles)
- [Windows Time hierarchy](https://learn.microsoft.com/en-us/windows-server/networking/windows-time-service/how-the-windows-time-service-works)
- [Current functional levels and interoperability](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-functional-levels)
- [Historical functional levels](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc754918(v=ws.10))
- [Domain controller upgrades](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers)
- [Raising functional levels](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/raise-domain-forest-functional-levels)
- [Trust type enum](https://learn.microsoft.com/dotnet/api/System.DirectoryServices.ActiveDirectory.TrustType)
- [Trust direction enum](https://learn.microsoft.com/dotnet/api/System.DirectoryServices.ActiveDirectory.TrustDirection)
- [Trust concepts](https://learn.microsoft.com/en-us/entra/identity/domain-services/concepts-forest-trust)

## Questions and Answers

Four mandatory questions answered in private chat from supplied course; 80 displayed XP. Exact expected answers for historical level, shortcut terminology and full RID role name corroborated by a public walkthrough search result. Actual platform acceptance unverified. Independent review: distinguish domain time coordination, standalone managed service account historical support, authentication shortcut trust, and unique RID pool coordination. Exact copied assessment prompts/answer sheet withheld in public documentation because module publication eligibility has not been independently established. No mandatory practical exercise. Next: submit, Mark Complete & Next, supply Section 7.
