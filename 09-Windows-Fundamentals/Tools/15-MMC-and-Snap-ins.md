# MMC and administrative console command reference

[Lesson](../11-Microsoft-Management-Console.md) · [Microsoft mmc syntax](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/mmc)

~~~cmd
mmc
mmc "%SystemRoot%\System32\services.msc"
mmc "%USERPROFILE%\Documents\Windows-Audit.msc" /a
~~~
Last command assumes existing custom file. /a author mode, /32 32-bit MMC, /64 64-bit MMC on compatible systems. No automatic elevation. PowerShell equivalent: mmc.exe "$env:SystemRoot\System32\services.msc".

| Command | Tool |
|---|---|
| services.msc | Services |
| eventvwr.msc | Event Viewer |
| compmgmt.msc | Computer Management |
| diskmgmt.msc | Disk Management |
| devmgmt.msc | Device Manager |
| lusrmgr.msc | Local Users and Groups |
| gpedit.msc | Local Group Policy |
| taskschd.msc | Task Scheduler |
| wf.msc | Advanced firewall |
| certmgr.msc | Current user certificates |
| certlm.msc | Computer certificates |
| perfmon.msc | Performance Monitor |

Availability varies by edition and features; no RSAT or other installation required. regedit, taskmgr, resmon are separate tools. Read-only alternatives:
~~~powershell
Get-CimInstance Win32_Service | Select-Object Name,State,StartName
Get-WinEvent -LogName System -MaxEvents 10
Get-CimInstance Win32_LogicalDisk | Select-Object DeviceID,Size,FreeSpace
~~~
~~~cmd
schtasks /Query /FO LIST
~~~
No commands executed; inspect only if authorized. No settings changed.
