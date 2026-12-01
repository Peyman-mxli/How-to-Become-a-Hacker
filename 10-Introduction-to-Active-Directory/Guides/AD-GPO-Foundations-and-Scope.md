# GPO foundations and scope

[Lesson](../13-Examining-Group-Policy.md)

## GPO foundations
Group Policy centrally configures Windows user and computer settings. Local Group Policy exists on Windows, but the graphical editor is not available on every edition. A GPO has a GUID and display name; multiple links can reference one GPO and multiple GPOs can be linked to a site, domain or OU. The Group Policy Container in AD and Group Policy Template in SYSVOL together represent a domain GPO. User and computer settings apply to eligible objects, not directly to groups; security filtering and WMI filters can narrow applicability. Administrative tools include GPMC and GroupPolicy PowerShell module.

Course examples: account password/lockout policies, removable media restrictions, password-protected screen locking, application execution restrictions (including CMD/PowerShell), logging/auditing, software deployment, installation restrictions, logon banners, preventing LM hash storage, startup/shutdown and logon/logoff scripts, and remote desktop session settings. Modern clarification: blocking individual shells is not a complete application-control boundary. RemoteFX screenshot is historical, not a recommendation to enable outdated graphics features.

Historical Windows Server 2008 example in course: seven-character minimum and three of four listed character categories (uppercase, lowercase, numbers, symbols). Minimum length and complexity are separate settings; Windows complexity rules also include name checks and other Unicode alphabetic characters. These are historical examples, not recommended modern password standards. For different domain account password policies, use fine-grained password policies for eligible users/global groups rather than separate OU-linked account policies. Default Domain Policy and Default Domain Controllers Policy are both created with a new domain. Default Domain Policy is normally linked at domain level and used for domain account policies; Default Domain Controllers Policy is linked to Domain Controllers OU for applicable DC baseline settings. The Default Domain Policy is not intrinsically highest precedence for every setting.

## References
- [Microsoft Group Policy processing](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing)
- [Group Policy scope](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
- [GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Group Policy background refresh](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/policy/background-refresh-of-group-policy)
- [gpupdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate)
- [Loopback processing](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/loopback-processing-of-group-policy)
- [Fine-grained password policies](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies)
- [Modeling and results](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-modeling-results)
Course basis: learner-supplied HTB Section 13. Microsoft references checked December 1, 2026.