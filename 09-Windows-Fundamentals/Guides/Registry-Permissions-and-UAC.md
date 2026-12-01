# Registry permissions and User Account Control

[Lesson](../05-Windows-Registry.md) · [Microsoft UAC settings](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/settings-and-configuration) · [EnableLUA policy](https://learn.microsoft.com/openspecs/windows_protocols/ms-gpsb/958053ae-5397-4f96-977f-b7700ee461ec)

Registry ACLs govern reading, value creation, subkey creation and security changes. HKCU usually supports appropriate personal settings; HKLM often requires elevation. Effective rights depend on ACL and security token. UAC controls administrative elevation, including Admin Approval Mode; not a replacement for least privilege. Use a standard account for ordinary work.

Read-only:
~~~cmd
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v EnableLUA
~~~
EnableLUA REG_DWORD 0x1 means enabled; 0x0 means disabled. Changes normally need administrative authorization and restart. The lab asks for disabled-state output; the expected answer is 0x0. No real policy change was executed. Keep UAC enabled on personal and production systems. The supplied lab's requested change belongs only on its authorized disposable target.

~~~powershell
Get-Acl -LiteralPath 'HKCU:\Software\HTB-Academy' | Format-List Owner,AccessToString
Get-ItemPropertyValue -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' -Name EnableLUA
~~~
Inspect approved keys, compare with baseline, protect logs/exports, document scope. Access denied may reflect missing rights; do not escalate unknown commands. For school software projects, use minimal access to configuration and never store unprotected credentials. No installations, live queries, reboots or modifications claimed.
