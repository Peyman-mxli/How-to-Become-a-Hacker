# Read-only Windows service permission audit

[Lesson](../07-Service-Permissions.md) · [SC reference](https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc)

~~~cmd
services.msc
sc.exe qc wuauserv
sc.exe query wuauserv
sc.exe qfailure wuauserv
sc.exe sdshow wuauserv
~~~
qc configuration, query status, qfailure recovery actions, sdshow service-object SDDL. Use sc.exe in PowerShell. Remote read-only query: sc.exe \\LAB_HOST query wuauserv (authorized host only). Error 5 is access denied; do not assume elevation guarantees access.

~~~powershell
$acl = Get-Acl -LiteralPath 'HKLM:\System\CurrentControlSet\Services\wuauserv'
$acl | Select-Object Owner,Group,Sddl
$acl.Access | Select-Object IdentityReference,RegistryRights,AccessControlType,IsInherited,InheritanceFlags,PropagationFlags
Get-CimInstance Win32_Service -Filter "Name='wuauserv'" | Select-Object Name,State,StartName,PathName
~~~
Registry ACL differs from SCM object descriptor. The historical binary is svchost.exe; inspect actual configuration before checking file ACL. Read-only example:
~~~cmd
icacls "C:\Windows\System32\svchost.exe"
icacls "C:\Windows\System32"
~~~
Do not stop services, change binary paths or ACLs. Check expected identity, recovery and permissions; document deviations, not exploitation. No commands run. No installation.
