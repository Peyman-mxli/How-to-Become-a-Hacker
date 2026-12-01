# Group Policy and application control

[Lesson](../12-Security-in-Active-Directory.md)

## Group Policy and application control
GPOs link to sites, domains and OUs; apply to users and computers subject to security filtering and other conditions. They do not link directly to security groups. Course categories:
| Policy | Purpose |
|---|---|
| Account Policies | Password, lockout and Kerberos settings |
| Local Policies | Audit, user-right assignments and security options |
| Software Restriction Policies | Legacy software execution restrictions |
| Application Control Policies | Control eligible executable, installer, script and packaged app execution |
| Advanced Audit Policy Configuration | Granular audit subcategories for access, logon, policy and privilege events |

Domain account password policy is not an arbitrary per-OU password policy; fine-grained policies can target eligible users/global security groups. AppLocker can apply rules to users/groups on targeted computers; App Control for Business is a separate stronger application-control option for supported environments. Blocking CMD or PowerShell alone does not create a robust security boundary. Test policy in audit mode and staged pilots before enforcement. No policy changes.

Restricted Groups has Members and Member Of semantics. Members list can remove existing unlisted memberships; Member Of specifies required parent memberships. Review scope, break-glass recovery and unintended removals. Avoid blanket Domain Admin membership on general systems; minimize local admin and RDP rights. Security groups grant role-based authorization, subject to actual ACLs, scope, token and host policy.

## References
- [Microsoft AD security best practices](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory)
- [Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)
- [App Control and AppLocker](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/appcontrol-and-applocker-overview)
- [AppLocker rule management](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/working-with-applocker-rules)
- [WSUS overview](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- [Service accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts)
- [gMSA management](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/getting-started-with-group-managed-service-accounts)
- [Restricted Groups policy](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/description-of-group-policy-restricted-groups)
- [Secure administrative hosts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/implementing-secure-administrative-hosts)
Microsoft search results checked December 1, 2026. Primary material: learner-supplied HTB Section 12.