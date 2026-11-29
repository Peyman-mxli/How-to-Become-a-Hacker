# WMI and CIM — Windows inventory

Built in; no download or installation necessary. [Microsoft CIM examples](https://learn.microsoft.com/en-us/powershell/scripting/samples/getting-wmi-objects--get-ciminstance-) · [OS class reference](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-operatingsystem).

WMI provides management classes and methods, while CIM is a standardized data model. In Windows PowerShell 5.1, use Get-WmiObject; PowerShell 7 uses Get-CimInstance instead.

```powershell
$PSVersionTable.PSVersion
Get-CimInstance -ClassName Win32_OperatingSystem |
  Select-Object Caption,Version,BuildNumber,OSArchitecture
Get-CimInstance Win32_Process | Select-Object -First 5 Name,ProcessId
Get-CimInstance Win32_Service | Select-Object -First 5 Name,State,StartMode
Get-CimInstance Win32_BIOS | Select-Object Manufacturer,SMBIOSBIOSVersion
```

The pipeline transmits objects. ClassName chooses a class; Select-Object filters properties; -First limits rows. Caption is product description, not the same as kernel version. Build identifies an OS release family, not cumulative update revision. BIOS/UEFI firmware initializes hardware. Process and service inventories support baseline comparison. Run in the assigned Windows session, not your WSL shell. For 'cmdlet not recognized', check PowerShell version. For authorization failures, verify scope and account rather than elevating blindly. For remote queries, legacy -ComputerName uses remote WMI; authorized CIM sessions usually use WS-Management. Local queries do not require a remote session. Service methods can change system state: not part of these read-only exercises.

Example: 10.0.19041 and Caption Microsoft Windows 10 Pro are illustrative; modern Windows 11 also reports NT 10.0. Check patch and edition lifecycle separately. Do not publish serials or user-sensitive fields.

[Back to lesson](../01-Introduction-to-Windows.md)
