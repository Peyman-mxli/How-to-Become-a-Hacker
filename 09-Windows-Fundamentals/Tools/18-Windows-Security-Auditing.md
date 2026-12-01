# Windows security audit command reference

[Lesson](../14-Windows-Security.md)

~~~powershell
(Get-LocalUser -Name 'bob.smith').SID.Value
Get-CimInstance Win32_UserAccount -Filter "Name='bob.smith' AND LocalAccount=True" | Select-Object Name,SID
Get-MpComputerStatus | Select-Object AntivirusEnabled,RealTimeProtectionEnabled,IsTamperProtected,AntivirusSignatureLastUpdated
Get-MpPreference | Select-Object EnableControlledFolderAccess,MAPSReporting,SubmitSamplesConsent
Get-AppLockerPolicy -Effective
Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard | Select-Object VirtualizationBasedSecurityStatus,SecurityServicesConfigured,SecurityServicesRunning
Get-NetFirewallProfile | Select-Object Name,Enabled
~~~
~~~cmd
whoami /user
whoami /groups
whoami /priv
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Run"
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce"
reg query "HKLM\Software\Microsoft\Windows\CurrentVersion\Run"
reg query "HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnce"
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved\Run"
gpresult /r
auditpol /get /category:*
taskmgr
~~~
Read-only inspection; availability and permissions vary. Get-LocalUser needs supported LocalAccounts module. StartupApproved data is implementation-specific; Task Manager Startup apps Disabled status verifies second question. Do not change startup, disable Defender, add exclusions, modify policy or extract SAM contents. No live execution. Published candidates and sources in lesson.
