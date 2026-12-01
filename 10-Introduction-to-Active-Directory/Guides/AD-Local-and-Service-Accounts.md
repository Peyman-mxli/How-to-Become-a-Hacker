# Local and service account identities

[Lesson](../09-User-and-Machine-Accounts.md)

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

- [Local accounts](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts)
- [Account lockout policy](https://learn.microsoft.com/en-us/windows/security/identity-protection/account-lockout-policy)
- [LocalSystem account](https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account)
- [Service accounts](https://learn.microsoft.com/en-us/entra/architecture/service-accounts-on-premises)
- [Computer account security](https://learn.microsoft.com/en-us/entra/architecture/service-accounts-computer)
