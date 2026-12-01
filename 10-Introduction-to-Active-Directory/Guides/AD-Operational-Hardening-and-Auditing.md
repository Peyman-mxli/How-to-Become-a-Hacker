# Operational hardening and auditing

[Lesson](../12-Security-in-Active-Directory.md)

## CIA triad and defense in depth
Confidentiality restricts information to authorized identities. Integrity protects accuracy and authorized modification. Availability keeps required services and data accessible. The course describes tradeoffs in centralized directory design; this is its framing, not a claim that availability or confidentiality always outranks integrity. A usable directory needs all three. Defense in depth combines asset inventory, patches, configuration control, endpoint security, training, segmentation, least privilege, monitoring and tested recovery. AD hardening is an ongoing operational process, not a single tool or setting.

## Operational hardening and monitoring
WSUS (Windows Server Update Services) provides controlled update distribution. Configuration Manager (historically SCCM) provides more extensive management and uses WSUS for applicable software-update infrastructure. Modern update: WSUS is deprecated with no new features, but Microsoft continues production support and security/quality updates according to lifecycle. Inventory OS support, pilot patches, prioritize critical fixes, monitor compliance and plan recovery. Configuration Manager licensing is separate; no purchase or installation needed.
Log account creations, membership changes, password resets, policy changes, directory object changes, authentication failures and sensitive privilege events. Centralize logs, protect retention and correlate patterns; one event alone does not prove an attack. Example signals: 4625 failed logon, 4720 user creation, 4728 global group member added, 4732 local group member added, 4756 universal group member added, 5136 directory object modification, 4769 service ticket request, 4672 special privileges at logon. Availability of events depends on audit configuration; 4769 is common legitimate activity and not proof of Kerberoasting. 
Review stale users, computers and service identities, validate activity and dependencies, disable under approval, retain or delete according to policy. lastLogonTimestamp can be approximate; do not base destructive actions on it alone. Audit privileged groups, local administrators, delegated ACLs, file shares, GPO ownership and remote-access rights. Limit unnecessary DC roles; separate IIS/web, Exchange and database workloads as appropriate. Network segmentation and protected backups limit impact and improve recovery. No live audit or configuration changes performed.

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