# Windows service and process command reference

[Lesson](../06-Windows-Services-and-Processes.md) · [Get-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service) · [Win32_Service](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-service)

~~~powershell
Get-Service | Where-Object { $_.Status -eq 'Running' } | Select-Object -First 2 | Format-List
Get-CimInstance Win32_Service | Where-Object { $_.State -eq 'Running' -and $_.Name -like '*Update*' } | Select-Object Name,DisplayName,PathName
Get-CimInstance Win32_Service -Filter "Name='FoxitReaderUpdateService'" | Select-Object Name,State,PathName
Get-Process | Select-Object -First 5 Id,ProcessName,WorkingSet64
~~~
? = Where-Object, select = Select-Object, fl = Format-List; $_ is current object; -eq equality; -like wildcard; -and both conditions; -First limits. CIM PathName is binary command line including possible arguments, not necessarily a bare filename. StartName account, ProcessId running PID, StartMode startup. In authorized lab, check exact executable.

~~~cmd
services.msc
taskmgr
resmon
sc.exe query FoxitReaderUpdateService
sc.exe qc FoxitReaderUpdateService
tasklist /svc
~~~
query status; qc config including BINARY_PATH_NAME; tasklist /svc associates process and services. Use sc.exe, not ambiguous sc alias in PowerShell. Read-only inventory; no start/stop/modify, no installation. Output varies.
