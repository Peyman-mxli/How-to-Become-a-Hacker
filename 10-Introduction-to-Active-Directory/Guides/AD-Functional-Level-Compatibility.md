# Domain and forest functional-level compatibility

[Lesson](../06-Active-Directory-Functionality.md) · [Microsoft current matrix](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-functional-levels)

DFL >= FFL. DC OS versions differ from functional levels and member OS compatibility. Course historical DFL milestones:
| Level | Selected source capabilities | Historical listed DC OS |
|---|---|---|
| Windows 2000 native | Universal groups, nesting, group conversion, SID history | 2000, 2003, 2008, 2008 R2 |
| Windows Server 2003 | Netdom management, lastLogonTimestamp, well-known container redirection, constrained delegation, selective authentication | 2003, 2008, 2008 R2, 2012, 2012 R2 |
| Windows Server 2008 | DFSR support, Kerberos AES-128/256, fine-grained password policies | 2008, 2008 R2, 2012, 2012 R2 |
| Windows Server 2008 R2 | Authentication mechanism assurance, standalone managed service accounts | 2008 R2, 2012, 2012 R2 |
| Windows Server 2012 | KDC claims, compound authentication and Kerberos armoring | 2012, 2012 R2 |
| Windows Server 2012 R2 | Protected Users protections, authentication policies and silos | 2012 R2 |
| Windows Server 2016 | New Kerberos and credential protection features for smart-card-required accounts | 2016, 2019 |

Course forest milestones:
| Level | Feature |
|---|---|
| 2003 | Forest trusts, domain rename, support for introducing Windows Server 2008 RODCs under appropriate prerequisites |
| 2008 | New domains default to 2008 DFL; no additional forest-level features in source |
| 2008 R2 | AD Recycle Bin optional feature |
| 2012 | New domains default to 2012 DFL; no additional forest-level features in source |
| 2012 R2 | New domains default to 2012 R2 DFL; no additional forest-level features in source |
| 2016 | Privileged access management (PAM) with Microsoft Identity Manager |

Server 2025 adds functional level and optional 32 KB AD database page feature; 2019/2022 did not add levels. Modern compatibility per Microsoft (checked December 1, 2026):
| DC OS | 2025 | 2016 | 2012 R2 |
|---|---|---|---|
| 2025 | Yes | Yes | No |
| 2022 | No | Yes | Yes |
| 2019 | No | Yes | Yes |
| 2016 | No | Yes | Yes |
| 2012 R2 | No | No | Yes |
Historical lists not exhaustive; compatibility != lifecycle. Existing-domain Server 2025 promotion needs at least 2016 functional level. DFSR SYSVOL needed. No upgrades or level changes. Plan inventory, health checks, backup, compatibility and supported recovery procedure before changes.