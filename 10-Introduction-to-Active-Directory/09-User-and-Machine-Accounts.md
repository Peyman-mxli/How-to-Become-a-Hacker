# 09 — User and Machine Accounts

Module 10 | Section 9/16 | December 1, 2026 | Four questions, 80 displayed XP; acceptance pending.

[Module index](README.md) · [Local and service accounts](Guides/AD-Local-and-Service-Accounts.md) · [Naming attributes](Guides/AD-User-Naming-and-Migration.md) · [Account lifecycle](Guides/AD-Account-Lifecycle-and-Domain-Membership.md) · [Commands](Tools/09-AD-Account-Inspection.md) · [Offline explorer](Assets/09-AD-Accounts-Interactive.html)

Original notes based on learner-supplied HTB Section 9. Supplemental corrections are distinguished from source.

![Original framed learning panels](Assets/09-AD-Accounts.svg)

## Accounts and access tokens

After successful authentication Windows establishes a security context represented by an access token, containing identity SID, applicable group SIDs, privileges and other attributes. Processes and threads use security contexts for access checks. ACLs and other applicable policy determine resource authorization. Group-based rights simplify granting and revocation, but existing sessions/tokens may not reflect a change immediately. Password verification is one authentication mechanism, not the only one.

## Account categories

| Account | Type | Identifier | Context and scope |
|---|---|---|---|
| Administrator | Local account | RID 500 | Extensive local rights; rename/disable; lockout depends on current policy |
| Guest | Local account | RID 501 | Limited guest context; normally disabled |
| SYSTEM | Service identity | S-1-5-18 | Extensive local privileges; computer identity on network |
| Network Service | Service identity | S-1-5-20 | Limited local privileges; computer identity on network |
| Local Service | Service identity | S-1-5-19 | Limited local privileges; anonymous network credentials |
| Domain user | Domain account | Domain SID + RID | Domain identity; access subject to logon rights and ACLs |
| Computer | Domain account | Domain SID + RID | Machine identity, often SAM name ending in $ |
| krbtgt | Special domain account | Domain SID + RID 502 | Kerberos TGT key material; not ordinary interactive account |

The supplied lesson lists five default local account/service identities. Administrator and Guest are accounts; LocalSystem, NetworkService and LocalService are predefined service identities, not ordinary interactive users. Built-in Administrator RID 500 is relative to the issuing machine or domain authority. It can be renamed or disabled, not deleted. Historical claim of immunity to lockout is not universal: Microsoft now documents Allow Administrator account lockout policy. Installation defaults vary by version and setup. Guest is normally disabled; anonymous and guest authentication are not identical. Keep unnecessary guest access disabled. SYSTEM has extensive local privileges but is not a universal bypass of every security boundary; service profile information can exist, although it is not an ordinary user profile. LocalSystem and NetworkService normally present machine credentials for network access on a domain member; LocalService presents anonymous credentials. Network access depends on resource authorization. A member computer's SYSTEM context is distinct from its domain computer account and from domain admin. SYSTEM on a DC is particularly sensitive. Use minimum necessary service identity, separate ordinary and privileged accounts, and avoid excessive machine-account rights.

## Naming and identity

| Attribute | Fictional example | Purpose |
|---|---|---|
| userPrincipalName | alex@corp.example | User logon name; email-like, not necessarily mailbox address |
| objectGUID | 550e8400-e29b-41d4-a716-446655440000 | 128-bit object identifier stable for the same object under rename/move |
| sAMAccountName | alex | Legacy-compatible logon name |
| objectSid | S-1-5-21-111111111-222222222-333333333-1101 | Principal identity for authorization |
| sIDHistory | Prior SID(s), if present | Migration-related previous identifiers; review retained access |

The course's expected stable identifier is ObjectGUID. The GUID value is stable for the same object through rename and ordinary move. Deleted objects may be retained during deletion lifecycle, but deletion is not permanent lookup availability; a newly created account with the same name gets a new GUID and SID. Cross-domain migration may assign a new SID and preserve the former SID in sIDHistory. The object's SID identifies the principal, not the complete group membership list; the token includes applicable group SIDs. UPN is often email-like, but need not match email. The supplied Get-ADUser output demonstrates DistinguishedName, Enabled, GivenName, Name, ObjectClass, ObjectGUID, SamAccountName, SID, Surname and UserPrincipalName. Original example uses fictional names/IDs rather than source instance values.

## Lifecycle and domain membership

Organizations provision accounts for people and services. The course's example of 1,000 employees and 1,200+ accounts illustrates separate admin and service identities, not a fixed ratio. A possible illustrative distribution is 1,000 employee accounts, 80 additional admin identities and 120 service accounts. Account types do not dictate effective access; verify roles, group membership, delegation and resource ACLs. Ordinary domain users often have broad directory metadata read access, not universal read-only restrictions. Enterprise Admins is a highly privileged forest-wide group, not simply one domain's administrator. Disabled former employee accounts may be kept under a retention policy, e.g. Former Employees OU. Disable account, remove unnecessary privileges, revoke active access where applicable, review service dependencies and audit before deletion. OU location alone is not revocation. Weak/reused credentials, unauthorized software and excessive privileges are risks; layered controls reduce exposure.

| Feature | Domain-joined | Workgroup |
|---|---|---|
| Identity | Central domain identities plus applicable local identities | Local accounts per computer |
| Management | Domain GPO and centralized administration | Local settings or separate management tools |
| Logon | Domain identity subject to logon rights and policy | Account recognized by the local authority |
| Sharing | Centralized identity and resource ACLs | Possible with explicitly authorized credentials and configuration |

A local identity from one machine does not automatically authenticate as that identity on another domain member. A workgroup machine can still access authorized network resources using appropriate credentials. Domain membership does not automatically grant logon to every domain host; logon rights, policy, connectivity and host configuration matter. Domain membership does not automatically roam user profiles. Machine accounts have many normal authenticated directory-read capabilities, but their effective rights differ from human users and vary by configuration and trust. The course mentions remote code execution and privilege escalation as later study; no exploit, credential collection or live enumeration performed.

## KRBTGT

Every AD domain has a special krbtgt account whose keys protect Kerberos ticket-granting tickets. It is not a normal interactive service user and cannot be enabled as such. The source highlights Golden Ticket risk: compromise of the KDC's TGT key material undermines ticket trust and can permit forged tickets. Treat as a severe domain identity compromise. Protect DCs, restrict access to replication and backups, monitor anomalous authentication, and use approved incident response and recovery procedures. No ticket forging, credential extraction or key rotation performed.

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

## Project comparison

Hypothetical UniTrack/ProTrack-MX: stable internal identifiers, separate authentication and authorization, scoped service accounts, role-based access, account deactivation and audit retention. No project modification.

## References

Microsoft documentation search results retrieved December 1, 2026:
- [Local accounts](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts)
- [Account lockout policy](https://learn.microsoft.com/en-us/windows/security/identity-protection/account-lockout-policy)
- [Access tokens](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-tokens)
- [Security identifiers](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers)
- [User naming attributes](https://learn.microsoft.com/en-us/windows/win32/ad/naming-properties)
- [Object names and identities](https://learn.microsoft.com/en-us/windows/win32/ad/object-names-and-identities)
- [LocalSystem account](https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account)
- [Service accounts](https://learn.microsoft.com/en-us/entra/architecture/service-accounts-on-premises)
- [Computer account security](https://learn.microsoft.com/en-us/entra/architecture/service-accounts-computer)
- [AD accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-default-user-accounts)
- [Privileged accounts and groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory)

## Questions and Answers

Four mandatory answers supplied privately from the course (80 displayed XP). Acceptance and earned XP unverified. Independent conceptual review: local identity scope differs from domain identity; built-in administrator has authority-relative RID 500; SYSTEM has extensive local authority; objectGUID identifies the same directory object through its lifetime. Exact assessment prompts and instance-specific identifiers omitted from public notes because module publication eligibility remains unverified. No mandatory practical exercise. Next: submit, Mark Complete & Next, supply Section 10.
