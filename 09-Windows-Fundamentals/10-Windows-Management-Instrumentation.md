# 10 — Windows Management Instrumentation (WMI)

Module 09 | Section 10/15 | December 1, 2026 | One mandatory +20 question; acceptance pending.

[Module index](README.md) · [Architecture](Guides/WMI-Architecture.md) · [WMIC reference](Tools/13-WMIC.md) · [Modern CIM reference](Tools/14-CIM-and-WMI-Methods.md) · [Offline explorer](Assets/10-WMI-Interactive.html)

## Mandatory answer first

00329-10280-00000-AA938. Three checked public walkthroughs corroborate the operating-system product serial for this lab. An older build 18362 walkthrough reports 00329-10284-98099-AA406; the actual assigned instance remains unverified. The supplied example 00123-00123-00123-AAOEM is illustrative and not the expected answer. Query Win32_OperatingSystem.SerialNumber, not BIOS serial or a product activation key.

~~~powershell
(Get-CimInstance -ClassName Win32_OperatingSystem).SerialNumber
Get-WmiObject -Class Win32_OperatingSystem | Select-Object -ExpandProperty SerialNumber
~~~
~~~cmd
wmic os get SerialNumber
~~~
Use existing tools only. Modern CIM preferred. No live query or installation.

## WMI architecture

Windows Management Instrumentation is Microsoft's Windows management infrastructure, available since Windows 2000 as a core OS component. It implements management concepts based on WBEM and CIM (Common Information Model). PowerShell is a consumer/interface, not the parent subsystem. WMI supports local and authorized remote system administration, monitoring, inventory and events. Winmgmt coordinates management requests; its startup behavior depends on OS configuration and dependencies.

![Original framed diagrams](Assets/10-WMI.svg)

| Supplied component | Technical role |
|---|---|
| WMI service | Winmgmt coordinates consumers, providers and repository |
| Managed objects | Physical/logical resources, e.g. services or disks |
| WMI providers | Retrieve management data and implement supported operations |
| Classes | Schemas describing properties and methods of managed objects |
| Methods | Operations defined by a class, subject to provider implementation and authorization |
| WMI repository | Stores class definitions and static/persisted data; dynamic data generally obtained on demand |
| CIM Object Manager | CIMOM coordinates requests and dispatches to providers |
| WMI API | Interfaces for consumer applications |
| WMI consumer | Script, management tool or application requesting data or events |

Original flow: PowerShell consumer -> interface -> CIMOM -> provider -> managed resource -> structured response. Repository supplies schema and persistent data. Namespace organizes classes, e.g. root\cimv2, root\default, root\subscription. A class is a schema; an instance is a specific managed object; a property describes an attribute; a method performs a supported action. Not all classes expose the same operations. WMI is useful for system status, permission/configuration management, property changes, process management, scheduling and logging. These operations have different permissions and effects. This lesson uses read-only inventory and a harmless illustrative file-method example, not remote code execution, persistence or lateral movement.

## WMIC

Windows Management Instrumentation Command-line (wmic.exe) is deprecated and removed or unavailable on some modern Windows installations. WMI itself remains supported. Microsoft recommends PowerShell alternatives. Check command availability before using historical examples; do not install WMIC just for training.

~~~cmd
wmic /?
wmic computersystem get name
wmic os list brief
wmic os get SerialNumber
~~~

Interactive wmic opens its legacy shell where available; exit closes it. Alias os maps to operating-system management; computersystem to computer system. LIST is a verb; BRIEF selects a concise display. GET selects named properties. The source historical output:
~~~text
BuildNumber  Organization  RegisteredUser  SerialNumber             SystemDirectory      Version
19041                      Owner           00123-00123-00123-AAOEM  C:\Windows\system32  10.0.19041
~~~
The example's SerialNumber is not verified target data. Version is OS version, BuildNumber build, SystemDirectory system binaries directory, RegisteredUser installation registration name (not current login), Organization registered organization, SerialNumber product ID (not activation key).

### Global switches from supplied help

| Switch | Role |
|---|---|
| /NAMESPACE | Select class namespace |
| /ROLE | Select alias definition namespace |
| /NODE | Select target computer(s) |
| /IMPLEVEL | Set client impersonation level |
| /AUTHLEVEL | Set authentication level |
| /LOCALE | Set client language |
| /PRIVILEGES | Request privilege setting |
| /TRACE | Diagnostic tracing |
| /RECORD | Record commands/output |
| /INTERACTIVE | Set interactive mode |
| /FAILFAST | Configure fast failure behavior |
| /USER | Session account |
| /PASSWORD | Session password |
| /OUTPUT | Redirect output |
| /APPEND | Append output |
| /AGGREGATE | Configure aggregate mode |
| /AUTHORITY | Select connection authority |
| /?[:BRIEF or FULL] | Help |

Refer to installed help for exact syntax and version differences. Avoid command-line passwords and unapproved remote queries. Logs may contain sensitive output. Global switches precede command; verbs, adverbs and property lists depend on alias.

## WMI and PowerShell

Legacy Windows PowerShell 5.1 cmdlets Get-WmiObject and Invoke-WmiMethod are not available in PowerShell 6+. They are cmdlets, not standalone modules. Modern Get-CimInstance and Invoke-CimMethod are preferred.

~~~powershell
Get-WmiObject -Class Win32_OperatingSystem |
    Select-Object SystemDirectory,BuildNumber,SerialNumber,Version |
    Format-Table
Get-CimInstance -ClassName Win32_OperatingSystem |
    Select-Object SystemDirectory,BuildNumber,SerialNumber,Version |
    Format-Table
~~~
-Class or -ClassName selects schema; pipeline passes objects; Select-Object selects properties; ft is alias for Format-Table (use formatting at end). -ExpandProperty returns the scalar value rather than a property wrapper. Source output build 19041, version 10.0.19041 and illustrative product ID; not a live observation.

| Class | Example fields |
|---|---|
| Win32_OperatingSystem | Caption, Version, BuildNumber, SerialNumber |
| Win32_ComputerSystem | Name, Manufacturer, Model |
| Win32_BIOS | Manufacturer, SMBIOSBIOSVersion, SerialNumber |
| Win32_Process | Name, ProcessId, ParentProcessId |
| Win32_Service | Name, State, StartName |
| Win32_LogicalDisk | DeviceID, FileSystem, Size, FreeSpace |
| CIM_DataFile | Name, FileSize |

Operating-system product ID differs from BIOS/firmware serial, disk volume serial, hardware product identifier and activation key. Firmware values can be placeholders, particularly in virtual machines.

## Original supplemental material: WQL and CIM discovery

WQL (WMI Query Language) is a SQL-like query language for WMI data, not a general relational SQL database. Query only needed classes and properties.

~~~powershell
Get-CimClass -Namespace root/cimv2 -ClassName Win32_OperatingSystem
Get-CimInstance -ClassName Win32_OperatingSystem -Property Caption,BuildNumber,Version
Get-CimInstance -Query "SELECT Name, State FROM Win32_Service WHERE State='Running'" |
    Select-Object Name,State
Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DriveType=3" |
    Select-Object DeviceID,FileSystem,Size,FreeSpace
~~~
-Property limits requested properties; -Filter supplies WQL predicate; -Query supplies complete query. DriveType 3 local fixed disk. -Namespace selects namespace. A missing class may indicate wrong namespace, OS edition or provider availability. Access denied is not proof of a broken provider. Legacy remote WMI commonly uses DCOM/RPC; remote CIM sessions commonly use WS-Man, with DCOM option on supported Windows clients. Permissions, firewall and remote configuration matter; no remote access required for homework.

## WMI methods and ReturnValue

The lesson uses Invoke-WmiMethod with -Path selecting CIM_DataFile by Name, -Name Rename selecting its method, and -ArgumentList supplying new filename. The source filenames relate to a security exercise; instead use a deliberately created harmless scratch file for illustration. Never rename unrelated existing files. No practical execution is required here.

Illustrative syntax for a synthetic file already created exclusively for this example, assuming destination absent:
~~~powershell
Invoke-WmiMethod -Path "CIM_DataFile.Name='C:\WmiDemo\sample.txt'" -Name Rename -ArgumentList "C:\WmiDemo\renamed.txt"
~~~
Microsoft's documented Rename returns 0 on success; other values indicate error. ReturnValue is method-specific, not a universal process exit status. The historical result also includes __GENUS (object kind), __CLASS (__PARAMETERS), __SUPERCLASS, __DYNASTY, __RELPATH, __PROPERTY_COUNT, __DERIVATION, __SERVER, __NAMESPACE, __PATH and PSComputerName; metadata can be blank for a returned parameter object. These are distinct from the method result. A query is read-only, a method may mutate state. In normal file administration Rename-Item is often simpler; no command executed. Modern CIM method example uses a precisely selected input instance and a named parameter dictionary (check method schema via Get-CimClass before using). For Rename, the target parameter is FileName. WQL literal escaping requires doubled backslashes in a path predicate. Example syntax, only for an existing dedicated synthetic file:
~~~powershell
$file = Get-CimInstance -ClassName CIM_DataFile -Filter "Name='C:\\WmiDemo\\sample.txt'"
# Illustrative only; changes file name if executed.
Invoke-CimMethod -InputObject $file -MethodName Rename -Arguments @{FileName='C:\WmiDemo\renamed.txt'}
~~~
Check exact file and destination first; no file created, renamed or deleted in this lesson.

## Defensive use and evidence

Inventory OS builds against approved patch baselines, compare running service configuration with expected state, investigate resource usage, review management access and monitor WMI activity. Windows Event Viewer > Applications and Services Logs > Microsoft > Windows > WMI-Activity > Operational can provide relevant evidence when available. A WMI event alone is not proof of malicious behavior. Avoid broad or expensive queries, protect collected identifiers, limit permissions, keep systems patched and use approved management channels. For hypothetical UniTrack/ProTrack-MX Windows hosting, WMI/CIM can support deployment inventories, service monitoring and repeatable QA evidence. No real project changes.

## References

- [Microsoft WMI architecture](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-architecture)
- [WMI infrastructure](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-infrastructure)
- [WMIC reference](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic)
- [Microsoft WMIC removal guidance](https://support.microsoft.com/en-us/servicing/os/windows/docs/2025/09/windows-management-instrumentation-command-line-wmic-removal-from-windows)
- [Working with WMI and CIM](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/07-working-with-wmi)
- [Win32_OperatingSystem](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-operatingsystem)
- [WQL](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_wql)
- [Invoke-WmiMethod](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/invoke-wmimethod?view=powershell-5.1)
- [CIM_DataFile Rename](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/rename-method-in-class-cim-datafile)
- [HTB course](https://academy.hackthebox.com/course/preview/windows-fundamentals) · [Publication rules](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)
Use WMI to find the serial number of the system.

~~~text
00329-10280-00000-AA938
~~~

Explanation: Win32_OperatingSystem.SerialNumber is the operating-system product serial identification number. Use (Get-CimInstance -ClassName Win32_OperatingSystem).SerialNumber or legacy commands above. Do not substitute BIOS serial or the sample product ID.

Sources checked December 1, 2026: [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals), [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/), [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md) all report this value (normalized ASCII hyphens). [Older walkthrough](https://github.com/luisrodrigues154/Cyber-Security/blob/master/HackTheBox_Academy/Windows_Fundamentals/notes.md) reports 00329-10284-98099-AA406 for build 18362. Microsoft confirms property meaning, not target value.

Verification: three corroborating public sources, older variant documented; live target and HTB acceptance pending. No commands, installations, file changes or earned XP verified. Temporary endpoint/password excluded. Next: submit, Mark Complete & Next, Section 11.
