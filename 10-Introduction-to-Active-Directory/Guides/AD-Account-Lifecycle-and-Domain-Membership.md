# Account lifecycle and domain membership

[Lesson](../09-User-and-Machine-Accounts.md)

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

[Microsoft AD accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-default-user-accounts)
