# Identity and credential hardening

[Lesson](../12-Security-in-Active-Directory.md)

## Local and service identity protection
LAPS (Local Administrator Password Solution) manages unique rotating local administrator credentials, reducing risk from shared local passwords. The course mentions 12/24-hour examples; rotation intervals and recovery permissions must be configured for business needs. Modern update: native Windows LAPS is built into supported Windows releases; legacy Microsoft LAPS is deprecated as of Windows 11 23H2 and later. Native LAPS supports appropriate AD or Entra backup and AD password encryption where prerequisites are met. Do not retrieve, print or publish passwords. Rotation limits one pathway, not every lateral movement technique.
A group Managed Service Account (gMSA) is a domain-managed service identity for eligible workloads on one or multiple authorized hosts. The course describes a domain-generated 120-character password and automatic rotation. Host authorization to retrieve managed credentials and the account's service permissions remain sensitive. gMSA reduces manual password handling, not all service-account risk. Use only required privileges, review permitted hosts and service compatibility. No deployment or secrets accessed.
Separate daily user and privileged administrator accounts (fictional alex and alex_adm), with different credentials. Use hardened administrative endpoints and restrict privileged logons. Course recommends Domain Admins sign in only to DCs rather than general endpoints; modern guidance also supports dedicated secure administrative hosts for authorized administration. Protect administrative workstations as part of the identity tier. Long unique passphrases or generated passwords and common-password screening are more useful than relying on complexity alone. Course recommends at least 12 characters for ordinary users and longer for privileged accounts; actual minimums should follow current organizational standards and threat model. Use MFA at appropriate remote-access and privileged identity boundaries, preferably phishing-resistant when supported. RDP MFA alone does not cover other authentication paths.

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