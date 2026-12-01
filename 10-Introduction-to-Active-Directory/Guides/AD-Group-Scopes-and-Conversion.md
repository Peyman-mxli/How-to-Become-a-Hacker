# Group scopes and conversions

[Lesson](../10-Active-Directory-Groups.md)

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

## References
- [Microsoft security groups and scopes](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
- [Microsoft group conversion constraints](https://learn.microsoft.com/en-us/windows/win32/ad/changing-a-groupampaposs-scope-or-type)
- [Microsoft group objects and attributes](https://learn.microsoft.com/en-us/windows/win32/ad/group-objects)
- [Microsoft nesting rules](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-authsod/d3ca79c3-0386-42f8-979b-4376977dcd5e)
- [Microsoft groupType flags](https://learn.microsoft.com/en-us/windows/win32/adschema/a-grouptype)
- [Microsoft Get-ADPrincipalGroupMembership](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adprincipalgroupmembership)
Selected Microsoft documentation retrieved December 1, 2026. Primary material: learner-supplied HTB Section 10.