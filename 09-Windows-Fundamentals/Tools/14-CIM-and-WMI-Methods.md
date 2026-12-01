# PowerShell WMI and modern CIM reference

[Lesson](../10-Windows-Management-Instrumentation.md) · [Working with WMI](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/07-working-with-wmi) · [Rename method](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/rename-method-in-class-cim-datafile)

~~~powershell
Get-WmiObject -Class Win32_OperatingSystem | Select-Object SerialNumber
(Get-CimInstance -ClassName Win32_OperatingSystem).SerialNumber
Get-CimInstance -ClassName Win32_ComputerSystem | Select-Object Name,Model
Get-CimInstance -ClassName Win32_BIOS | Select-Object SerialNumber
Get-CimInstance -Query "SELECT Name, State FROM Win32_Service WHERE State='Running'"
Get-CimClass -Namespace root/cimv2 -ClassName Win32_OperatingSystem
~~~
Legacy WMI cmdlets Windows PowerShell 5.1 only; modern CIM preferred. ClassName selects schema, Property projects fields, Filter applies WQL predicate, Query supplies WQL, Namespace chooses grouping. Select-Object -ExpandProperty returns value. OS serial and BIOS serial differ. Legacy remote WMI DCOM/RPC; remote CIM commonly WS-Man. No remote connection needed.

Method illustration for an existing synthetic scratch file, destination absent:
~~~powershell
Invoke-WmiMethod -Path "CIM_DataFile.Name='C:\WmiDemo\sample.txt'" -Name Rename -ArgumentList "C:\WmiDemo\renamed.txt"
~~~
Path selects instance; Name method; ArgumentList parameters. ReturnValue 0 for this method indicates success; nonzero error. Return codes are method-specific. Invoke-CimMethod uses MethodName and Arguments dictionary, usually with InputObject for instance methods. Do not run on unrelated files. Read-only queries suffice for homework. No file operations executed.
