# SMB firewall, authentication and monitoring

[Lesson](../04-NTFS-vs-Share-Permissions.md) · [Secure SMB](https://learn.microsoft.com/windows-server/storage/file-server/smb-secure-traffic) · [Audit File Share](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-file-share)

Firewall profiles Public, Private and Domain govern scoped rules. SMB access can fail due to route, TCP 445, profile, source-address restriction or SMB service; workgroup membership is not a universal firewall criterion. Keep firewall enabled; use specifically approved SMB-In rules. Do not expose SMB publicly. Local SAM accounts and AD domain accounts differ; domain hosts may authenticate local identities, domain authentication normally Kerberos/NTLM. Everyone is broad, not automatic anonymous access.

~~~powershell
Get-NetConnectionProfile
Get-NetFirewallProfile | Select-Object Name,Enabled
Get-SmbShare | Select-Object Name,Path,Description
Get-SmbShareAccess -Name 'Company Data'
Get-SmbSession
Get-SmbOpenFile
Get-WinEvent -FilterHashtable @{LogName='Security';Id=5140,5145;StartTime=(Get-Date).AddHours(-1)} -MaxEvents 20
~~~
Read-only commands; some require administrative permission. Empty events may reflect audit policy/retention, not absence of activity.

Computer Management (compmgmt.msc) > Shared Folders > Shares, Sessions, Open Files. Event Viewer (eventvwr.msc) > Windows Logs > Security. Event 5140 share accessed, 5145 detailed share check, 5142/5143/5144 creation/modification/deletion, 4624/4625 logon success/failure, 4663 audited object access. Screenshot 5059 means key migration, not an SMB event. Correlate time, account, client address, logon ID and rights. Audit events depend on policy, SACL where applicable, retention and privilege. No actual query or configuration change. Defend against broad writable shares, ransomware and privileged-account compromise with least privilege, segmentation, backups and review.
