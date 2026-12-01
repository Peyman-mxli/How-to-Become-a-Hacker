# 04 — Active Directory Terminology

Module 10 | Section 4/16 | December 1, 2026 | Five mandatory questions, 100 XP displayed; acceptance pending.

[Module index](README.md) · [Object identity](Guides/AD-Object-Identity-and-Schema.md) · [FSMO and replication](Guides/AD-FSMO-and-Replication.md) · [Deletion and recovery](Guides/AD-Object-Recovery.md) · [Security and policy](Guides/AD-Policy-and-Protected-Accounts.md) · [Read-only command reference](Tools/04-AD-Terminology-Inspection.md) · [Offline explorer](Assets/04-AD-Terminology-Interactive.html)

## Terminology glossary

Independent notes on every supplied term. The lesson is the basis; supplemental distinctions are identified below. No live system, credential retrieval, account modification, schema change or install is required.

| Term | Definition and context |
|---|---|
| Object | Directory record representing an entity such as a user, printer, computer or OU. |
| Attributes | Properties of an object; LDAP names include displayName, givenName and dNSHostName. |
| Schema | Blueprint of permissible classes and attributes, including mandatory and optional properties. RDS01 is an instance of computer class. |
| Domain | Logical directory partition and identity administration scope. |
| Forest | One or more domains sharing schema, configuration and forest-wide capabilities. |
| Tree | One or more domains with a contiguous DNS namespace. Forest may contain inlanefreight.local and ilfreight.local trees, each with a corp child. |
| Container | Directory object that can contain other objects. |
| Leaf | Object at an end of the directory hierarchy, without child objects in that example. |
| GUID | 128-bit objectGUID assigned to every AD-created object. Stable under rename or move of the same object; not a physical network address. |
| Security principals | Accounts and security groups identified by SIDs. Processes and threads act using security tokens, not a unique newly assigned account SID per process. Local principals managed by SAM. |
| SID | Security identifier of a principal; domain SID plus RID for domain accounts. Token includes user/group SIDs and privileges; well-known SIDs have fixed meaning. |
| DN | Distinguished Name: full directory path, e.g. CN=bjones,OU=IT,OU=Employees,DC=inlanefreight,DC=local. |
| RDN | Relative Distinguished Name: CN=bjones in the example, including attribute type. Unique among siblings, not necessarily across directory. |
| sAMAccountName | Legacy logon name bjones. User accounts use domain-unique names, 20 characters or fewer for compatibility. |
| userPrincipalName | UPN, e.g. bjones@inlanefreight.local. Optional attribute; suffix need not match the account domain DNS name. |
| FSMO roles | Five single-master responsibilities for selected operations in otherwise multimaster AD. |
| Global Catalog | GC-enabled DC holds complete local domain replica (subject to DC type) and partial replicas of other forest domains; supports forest-wide lookup and universal group membership. |
| RODC | Read-only domain controller; inbound directory replication; password caching controlled by Password Replication Policy. |
| Replication | Synchronizes eligible directory partitions; KCC constructs replication topology. Replication is not a backup. |
| SPN | Service Principal Name, unique service identity associated with the account running the service. |
| GPO | Group Policy Object; unique GUID, directory and SYSVOL components, user/computer settings, applicable links and filters. |
| ACL | Access Control List containing ordered ACEs. |
| ACE | Access Control Entry naming trustee and access mask/flags; allow, deny or audit depending on ACE type. |
| DACL | Discretionary ACL controls allowed/denied access. Null DACL generally grants discretionary access; empty DACL grants none, subject to other rules. |
| SACL | System ACL specifies auditing and other system security information; audit policy also needed for event generation. |
| FQDN | Fully Qualified Domain Name, e.g. DC01.INLANEFREIGHT.LOCAL. |
| Tombstone | Retained deleted object with reduced attributes; stored in Deleted Objects container, isDeleted TRUE. Course calls tombstone a container; distinguish object from location. |
| AD Recycle Bin | Introduced Windows Server 2008 R2; recoverable deleted-object stage preserves attributes and links before recycled state. |
| SYSVOL | Domain policy files and scripts, replicated using DFSR in modern supported deployments; FRS is legacy. |
| AdminSDHolder | Per-domain security descriptor template for protected accounts/groups; SDProp periodically applies protections on PDC emulator, default 60 minutes. |
| dsHeuristics | Directory Service configuration string containing forest-wide behavior settings, including certain protected-group exclusions. Changes require careful governance. |
| adminCount | Attribute commonly set to 1 for protected accounts. Can remain 1 after removal from protected group, not definitive current privilege. |
| ADUC | Active Directory Users and Computers management console, commonly dsa.msc. |
| ADSI Edit | Low-level directory editing MMC, adsiedit.msc; powerful, avoid unapproved changes. |
| sIDHistory | Prior SIDs retained during migration; review authorization and SID filtering across trusts. |
| NTDS.DIT | AD database on DC; default C:\Windows\NTDS\ntds.dit. Sensitive directory and credential data; protect access and backups. |
| MSBROWSE | Legacy NetBIOS browser service name/marker associated with old LAN discovery, not modern replacement for SMB; CIFS is an SMB dialect. |

![Original framed terminology atlas](Assets/04-AD-Terminology.svg)

## Object model and names

Schema defines the allowed object classes and attributes. Instantiation means creating an instance of a class. Example: RDS01 is a computer instance; dNSHostName is a computer attribute. displayName describes display name, givenName first name, sAMAccountName legacy logon and userPrincipalName UPN. Schema is forest-wide. The source analogizes domains to cities and forests to countries; this is conceptual, not a literal administrative/security mapping. Trees with different DNS namespaces can belong to one forest; GC scope is the forest, not just a tree. A container can contain other objects; leaf means end of the naming subtree, not a fixed statement about every instance of an object class.

Name examples from source:
~~~text
CN=bjones,OU=IT,OU=Employees,DC=inlanefreight,DC=local
CN=bjones,DC=dev,DC=inlanefreight,DC=local
CN=bjones,DC=inlanefreight,DC=local
bjones
bjones@inlanefreight.local
DC01.INLANEFREIGHT.LOCAL
~~~
First three are DNs with different paths; RDN CN=bjones is scoped to siblings. Last three represent SAM name, UPN and host FQDN. Source diagram places BJones beneath Users/Sales/Managers OUs; the exact names are illustrative. GUID stays stable when an existing object moves or is renamed, unlike DN. SID identifies security principal for authorization; cross-domain moves/migrations can change SID and preserve old ones in sIDHistory. GUID is not SID, MAC, password or login. Recreated objects generally have new GUID/SID. SID uniqueness applies to issuing authority; well-known SIDs are intentionally shared across systems. Processes use tokens, may impersonate a different context; PID identifies the process instance, not its own newly minted user SID. Access token contains account/group SIDs, privileges and other security context.

## FSMO and replication

The source presents a historical master-DC narrative. Technical clarification: AD DS has supported multimaster directory updates since introduction; the single writable PDC model belongs to older NT domains. Selected operations require one owner at a time, and role ownership can be moved. FSMO does not replace conflict resolution or make every operation dependent on a master. The first root DC holds all five roles by default; first DC of each new domain holds that domain's three roles. Role holders can be on different DCs; RODCs cannot own roles.

| FSMO role | Scope | Responsibility |
|---|---|---|
| Schema Master | Forest | Coordinates schema changes |
| Domain Naming Master | Forest | Coordinates addition/removal of domains and naming partitions |
| RID Master | Domain | Allocates RID pools to writable DCs |
| PDC Emulator | Domain | Password-change coordination, time hierarchy and other compatibility functions |
| Infrastructure Master | Domain | Maintains cross-domain object reference information where applicable |

For D domains in one forest the number of role assignments is 2 + 3D (not server count). Example D=3 gives 11 role assignments. An unavailable role can block or impair specific operations but does not automatically stop all authentication. KCC (Knowledge Consistency Checker) constructs replication connections. DCs replicate appropriate naming contexts, not every secret/object to every DC in every domain. Global Catalog holds forest-wide partial attribute set for other domains, plus its own domain replica; supports universal group membership and object searches. Group membership caching can help where no local GC exists. RODCs hold read-only replicas and can cache allowed credentials under Password Replication Policy; new RODCs do not ordinarily cache user passwords by default. Their own computer and per-RODC krbtgt accounts are special. Changes are handled by writable DCs, including applicable DNS updates; RODC administrator role separation helps branch deployments. Replication propagates deletions and mistakes too; use tested independent system-state/AD recovery backups.

## Service and policy identities

SPN associates service instance with service logon account for Kerberos mutual authentication. Fictional example HTTP/app.inlanefreight.local (service class and host). SPN is not a password or user logon name. GPO has GUID, AD Group Policy Container and SYSVOL Group Policy Template. Policy links at sites/domains/OUs, subject to inheritance, filters and permissions. User and computer policies differ. SYSVOL contains domain policy/script content accessible as authorized; never store secrets in scripts. Source mentions FRS; modern domains use DFS Replication (DFSR), and promotion of new Windows Server 2019 DCs requires DFSR for SYSVOL. Directory replication and file replication are separate.

## Security descriptors and privileged accounts

ACL contains ordered ACEs identifying a trustee, mask, inheritance and type. DACL evaluates applicable allow/deny entries and requested rights; multiple allows can satisfy a request. Null versus empty DACL differs; owner rights, privileges and mandatory restrictions may alter effective access. SACL supports audit entries and other system information; event generation requires appropriate audit policy and applicable ACE. AdminSDHolder is a template object, not merely a folder containing privileged users. SDProp on PDC emulator normally runs every 60 minutes and reapplies protection for protected groups/accounts. Protected membership drives protection; adminCount=1 is an indicator and may remain stale after group removal. Do not use adminCount as sole proof of current privilege. dsHeuristics can influence forest behavior and selected exclusions; do not change it for this lesson. sIDHistory supports migrations, but excess historical permissions and inappropriate trust filtering can create risk. Audit approved migration and role changes; no modification or abuse steps.

## Deleted object lifecycle

Course's Tombstone wording: expected quiz term Tombstone, technically the Deleted Objects container holds deleted objects; a tombstone is a deletion representation. Without Recycle Bin, deletion strips many attributes and retains tombstone with isDeleted=TRUE for tombstoneLifetime before garbage collection. With Recycle Bin enabled (Windows Server 2008 R2 introduction), deleted-object stage retains more information including linked values; after msDS-DeletedObjectLifetime it becomes a recycled object with fewer attributes, then is garbage collected after tombstone lifetime. Microsoft specifies that unset deleted-object lifetime defaults to effective tombstone lifetime, not universally 60 days. Course mentions 60/180 day values; actual settings depend on forest creation/configuration. Recycle Bin does not replace backups. Recovery without Recycle Bin may lose attributes. No restoration or enabling feature required.

## Management, storage and legacy discovery

ADUC (dsa.msc) offers account/group/computer administration; ADSI Edit (adsiedit.msc) exposes lower-level directory attributes and is risky for unapproved edits. NTDS.DIT is the AD database on DC, default path C:\Windows\NTDS\ntds.dit, with sensitive account credential material. Restrict DC and backup access. Writable DC holds its own domain credentials, not automatically passwords for every forest domain; RODC caching limited. Reversible encryption is recoverable password storage, not necessarily literal plaintext on disk; avoid except documented compatibility requirement. Source mentions credential theft and password cracking as risks; no extraction, cracking, pass-the-hash or copying of database. MSBROWSE refers to legacy browser service discovery via NetBIOS; nbtstat -A is historical remote name-table lookup, nltest can query DC discovery. CIFS is an SMB dialect, not a separate modern browsing replacement. Modern discovery depends on appropriate DNS/service discovery and SMB versions. No legacy protocol enabled.

## Optional read-only reference

Only on an authorized system with AD module and permission, not homework:
~~~powershell
Get-ADForest | Select-Object Name,SchemaMaster,DomainNamingMaster
Get-ADDomain | Select-Object DNSRoot,RIDMaster,PDCEmulator,InfrastructureMaster
Get-ADDomainController -Filter * | Select-Object HostName,IsGlobalCatalog,IsReadOnly
Get-ADUser -Identity 'bjones' -Properties DisplayName,UserPrincipalName |
    Select-Object Name,DistinguishedName,ObjectGUID,SID,SamAccountName,UserPrincipalName
~~~
bjones is the source's fictional account, not an actual verified target. Get-ADUser identity supports DN/GUID/SID/SAM account name; UPN not assumed supported as -Identity. No installation or execution. See tool reference for scope. Local token inspection: whoami /user, whoami /groups. Hypothetical UniTrack/ProTrack-MX comparison: stable identity IDs, schema validation, role access, audit, replication versus backups; no project modifications.

## References

Microsoft search results retrieved December 1, 2026:
- [Microsoft object identity](https://learn.microsoft.com/en-us/windows/win32/ad/object-names-and-identities)
- [Microsoft user naming attributes](https://learn.microsoft.com/en-us/windows/win32/ad/naming-properties)
- [Microsoft SID reference](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers)
- [FSMO roles](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles)
- [Replication concepts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts)
- [RODC password policy](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/ad-ds-installation-and-removal-wizard-page-descriptions)
- [SPN](https://learn.microsoft.com/en-us/windows/win32/ad/service-principal-names)
- [Deleted Objects container](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/non-administrators-view-deleted-object-container)
- [Deleted-object lifetime](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/1887de08-2a9e-4694-95e2-898cde411180)
- [Delete operation](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/6c21dd2f-40cd-4963-90a2-a7f657f319a4)
- [SYSVOL replication](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/sysvol-dfsr-migration-fails-after-in-place-upgrade)
- [Protected accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-c--protected-accounts-and-groups-in-active-directory)
- [adminCount residual state](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface)

Further reading: [HTB course](https://academy.hackthebox.com/course/preview/introduction-to-active-directory), [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines). Course publication eligibility still not independently established. Preserve original educational explanations instead of copied answer sheets.

## Questions and Answers

Five mandatory questions were answered in chat, directly from the supplied course. Question 4 expected course terminology was corroborated by a published walkthrough search result; Microsoft defines Deleted Objects as the actual container and tombstone as the deletion representation. Actual HTB submission acceptance pending. 100 displayed XP, not verified earned.

Independent conceptual review: Schema defines classes and attributes; SPN identifies a service instance; GPO contains user/computer policy; Deleted Objects holds deletion representations; NTDS.DIT is the protected AD database. No verbatim assessment prompts or exact public answer sheet until eligibility established.

Next: submit, Mark Complete & Next, Section 5. No practical lab required.
