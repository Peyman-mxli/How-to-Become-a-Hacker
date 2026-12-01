# AD continued learning roadmap

[Capstone](../16-Wrapping-It-Up.md)

My proposed sequence is based on conceptual dependencies, not a verified pricing or access catalogue. Use free material and existing authorized lab access only.

| Stage | Study | Evidence of understanding |
|---|---|---|
| 1 | Review architecture and authentication | Explain forest/domain/OU, SID versus GUID and authentication versus authorization. |
| 2 | LDAP | Explain DN, search scope, filter and attribute; review authorized read-only results. |
| 3 | PowerView concepts | Interpret memberships and delegated access; compare directory outputs. |
| 4 | BloodHound concepts | Explain nodes, edges, path reachability and stale data; prioritize least privilege. |
| 5 | Defensive review | Document a risk, proposed change, rollback and verification. |
| 6 | Authorized integrated lab | Record scope, baseline, observations, findings and retest. |

## Source catalogue

| [LDAP](https://academy.hackthebox.com/course/preview/active-directory-ldap) | Directory search, filters, object attributes and permissions. |
| [PowerView](https://academy.hackthebox.com/course/preview/active-directory-powerview) | Interpret directory discovery and access relationships. |
| [BloodHound](https://academy.hackthebox.com/course/preview/active-directory-bloodhound) | Model identity relationships and prioritize remediation. |
| [Enumeration & Attacks](https://academy.hackthebox.com/course/preview/active-directory-enumeration--attacks/tools-of-the-trade) | Advanced authorized AD assessment after the fundamentals. |
| [Active](https://youtu.be/jUc1J31DNdw) | Practice reading an authorized lab narrative. |
| [Resolute](https://www.youtube.com/watch?v=8KJebvmd1Fk) | Compare observations and verification. |
| [Forest](https://youtu.be/H9FcE_FMZio) | Study identity and privilege relationships. |
| [Cascade](https://youtu.be/mr-fsVLoQGw) | Practice organized evidence review. |
| [Dante](https://app.hackthebox.com/prolabs/overview/dante) | Broad simulated network with AD exposure. |
| [Offshore](https://app.hackthebox.com/prolabs/overview/offshore) | Intermediate simulated enterprise AD environment. |
| [AD Track](https://app.hackthebox.com/tracks/Active-Directory-101) | Curated machines of varied difficulty. |
| [HTB paths](https://academy.hackthebox.com/paths) | Compare available learning paths. |
| [0xdf](https://0xdf.gitlab.io/tags.html#active-directory) | Independent lab write-ups; observe publication and authorization rules. |
| [AD Security / Sean Metcal](https://adsecurity.org/?author=2) | Read independent AD security research. |
| [Microsoft AD security](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory) | Secure administration and monitoring. |
| [Microsoft training](https://learn.microsoft.com/en-us/training/paths/secure-windows-server-infrastructure/) | Defensive learning path. |

Do not treat the linked videos, Pro Labs or tracks as completed exercises or assume they are free. If access is restricted, defer rather than purchase. Distinguish independent understanding from copied walkthroughs. Do not publish restricted assessment answers or live credentials.

## Self-review

Explain why joining a domain does not by itself prove GPO enforcement. Explain why directory graph reachability is not proof of an exploitable condition. Explain how a defender can use identity relationship visibility to reduce unnecessary privileges.
