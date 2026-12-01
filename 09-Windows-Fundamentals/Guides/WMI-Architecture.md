# WMI architecture and object model

[Lesson](../10-Windows-Management-Instrumentation.md) · [Microsoft architecture](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-architecture)

WMI is an OS management infrastructure, not a PowerShell subsystem. Winmgmt coordinates consumer requests through CIMOM and providers. Repository stores schema and static data; providers deliver dynamic data. Consumer = management app/script; namespace = class grouping; class = schema; instance = managed object; property = attribute; method = operation. Managed objects include software, processes, services, hardware and configuration. WMI API exposes access. root\cimv2 is a common namespace. WMI queries may be read-only while methods can change state. Authorization and provider support determine access. Remote WMI and CIM transport differ; no remote management needed for this lab.

Example Get-CimInstance -ClassName Win32_OperatingSystem | Select-Object Caption,BuildNumber,Version. Win32_BIOS.SerialNumber is firmware serial; Win32_OperatingSystem.SerialNumber is OS product identification, not a product key. Use narrow queries and avoid publishing actual identifiers. WMI-Activity Operational log can support investigations; correlate with other evidence. No live queries or configuration changes.
