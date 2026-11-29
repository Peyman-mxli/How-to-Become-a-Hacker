# Windows directory structure and data placement

[Lesson](../02-Operating-System-Structure.md) · [Microsoft known folders](https://learn.microsoft.com/windows/win32/shell/knownfolderid) · [WOW64 redirector](https://learn.microsoft.com/en-us/windows/win32/winprog64/file-system-redirector)

## Architecture and location
C:\ is a volume root, not necessarily an entire physical disk. The EFI boot partition is distinct on UEFI systems. D: and E: may be other partitions, removable storage or mapped volumes. Use SystemDrive and SystemRoot rather than assuming C: everywhere. C:\folder is absolute, C:folder drive-relative.

## Profiles and machine-wide data
Program Files normally houses native applications, Program Files (x86) 32-bit applications on x64. ProgramData stores shared application data. Users contains profiles. Default is a template, Public is shared locally and network sharing depends on configuration. AppData is normally hidden: Roaming is intended for portable profile settings, Local for machine-specific cache/data, LocalLow for lower-integrity applications. Roaming does not guarantee synchronization. Hidden is not access control; ACLs matter.

~~~powershell
$env:USERPROFILE
$env:APPDATA
$env:LOCALAPPDATA
$env:ProgramData
$env:SystemRoot
~~~

## System directories
System is a historical compatibility directory. System32 is native (64-bit on x64); SysWOW64 stores 32-bit system binaries. WOW64 redirects many 32-bit accesses. Sysnative is a virtual alias where supported. DLLs are reusable binary libraries; loader rules are more complex than a fixed folder list. Consult [Microsoft DLL search order](https://learn.microsoft.com/en-us/windows/win32/dlls/dynamic-link-library-search-order). WinSxS services Windows components; hard links affect size calculations. Do not manually delete it. PerfLogs stores performance logs; Recovery and System Volume Information may be protected. Pagefile, swapfile and hibernation files serve memory/power functions. A junction is a reparse point, not necessarily a copy.

## Original application example
A hypothetical ExampleApp installs executable files under Program Files, machine settings under ProgramData, preferences under Roaming and disposable cache under Local. The locations alone do not prove appropriate ACLs. Avoid storing tokens in Public, user-writable executable directories or source control. Document unexpected folders, corroborate their owner/purpose and avoid destructive investigation. No live file access performed.
