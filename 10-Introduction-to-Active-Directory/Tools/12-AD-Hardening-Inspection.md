# Read-only hardening inspection

[Lesson](../12-Security-in-Active-Directory.md)

## Optional read-only inspection reference
On an owned Windows machine or authorized lab only:
~~~powershell
whoami /groups
gpresult /r
auditpol /get /category:*
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 10 HotFixID,InstalledOn
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625,4672} -MaxEvents 10 |
    Select-Object TimeCreated,Id
~~~
gpresult /r shows summary resultant policy; auditpol /get reads audit policy; Get-HotFix does not inventory every update; event access may require authorization. No command execution required. Do not export real identity details or secrets.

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