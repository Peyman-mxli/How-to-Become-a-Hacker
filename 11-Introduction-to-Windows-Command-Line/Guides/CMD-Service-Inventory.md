# CMD service inventory

## Service Control Manager and inspection

Services are managed by the Service Control Manager (SCM). SC.exe is the Windows command-line interface for service status, configuration and authorized management, locally or on a permitted remote computer. In Windows PowerShell 5.1, sc is normally an alias for Set-Content; use sc.exe explicitly.

```cmd
sc.exe
sc.exe query type= service
sc.exe query state= all
sc.exe query type= driver
sc.exe query EventLog
sc.exe queryex EventLog
sc.exe qc EventLog
```
The query syntax requires a space after each option's equals sign. An active service is not necessarily in the RUNNING state: pending and paused states are also possible. Enumeration can be incomplete due to access rights or buffer limits.

| Query option | Meaning |
|---|---|
| type= service | Win32 services |
| type= driver | Drivers |
| type= all | Both classes |
| state= active | Active entries |
| state= inactive | Inactive entries |
| state= all | Both |
| bufsize= N | Enumeration buffer size in bytes |
| ri= N | Resume enumeration at returned index |
| group= NAME | Filter by service group |

The supplied help also shows interactive service types, empty group filtering, and driver group NDIS. These are syntax illustrations, not actual results on the assigned target. queryex adds PID and flags; qc shows configuration rather than just runtime state.

The course lists Appinfo, AppXSvc, AudioEndpointBuilder, Audiosrv, BFE and BITS as active examples. Names are stable identifiers distinct from friendly display names. The sample type codes are printed in hexadecimal: 10 means own process, 20 shared process, 30 the combined Win32 type mask, 110 includes the interactive flag. Do not infer an exact hosting arrangement solely from a combined mask.

| Output field | Interpretation |
|---|---|
| SERVICE_NAME | Internal service identifier |
| DISPLAY_NAME | Human-readable name, when shown |
| TYPE | Service/driver type flags |
| STATE | Current numeric and symbolic state |
| Accepted controls | Controls advertised by the service in its current state, not caller permissions |
| WIN32_EXIT_CODE | Windows error/status |
| SERVICE_EXIT_CODE | Service-specific error when applicable |
| CHECKPOINT | Progress during pending operation |
| WAIT_HINT | Estimated milliseconds to next status update |
| PID | Hosting process ID in extended status; may be zero or not meaningful in some states |
| FLAGS | Extended flags |

Read-only status of security-related services can be useful for defensive inventory. A running antivirus service alone does not establish real-time protection, signature currency or overall health.

## Additional service inventory tools

```cmd
tasklist /svc
net start
wmic service list brief
```
Tasklist /svc maps running processes and PIDs to hosted services, including multiple services in svchost.exe. N/A means no services listed for that process in this view. The supplied sample includes lsass.exe hosting KeyIso, SamSs and VaultSvc; this is a historical inventory example, not a prompt to inspect process memory. NET START without a service argument lists started services. The related NET control verbs start, stop, pause and continue require authorization for state changes.

WMIC's service list brief shows ExitCode, Name, ProcessId, StartMode, State and Status for registered services, not just running ones. Historical examples include stopped manual services with PID 0 and running services with actual PIDs. Status OK does not necessarily mean RUNNING; startup mode is independent of current state. Microsoft deprecated WMIC beginning with Windows 10 21H1. Its August 2026 update documents removal from Windows 11 24H2 and later, so use supported PowerShell/CIM instead where unavailable.

```powershell
Get-Service | Select-Object Name,DisplayName,Status
Get-CimInstance Win32_Service | Select-Object Name,ProcessId,StartMode,State,Status
Get-Service -Name Spooler
sc.exe queryex EventLog
```
These are read-only alternatives; output depends on permissions and version. WMI itself is not synonymous with the deprecated WMIC executable.

## Assessment and practice status

Two mandatory questions, +30 XP each, answered privately from the supplied text. No live command execution, service state change, privilege escalation or security configuration changes required. No exact assessment sheet or temporary credentials/endpoints published. Section 9 upload indicates advancement from Section 8, not separately verified acceptance or XP. Optional safe practice: query a normal service, compare queryex with tasklist /svc, and inspect startup settings with qc. Next section according to source: Windows Scheduled Tasks.

- [SC query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-query)
- [SC configuration](https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc)
- [Service status structure](https://learn.microsoft.com/en-us/windows/win32/api/winsvc/ns-winsvc-service_status)
- [Service state transitions](https://learn.microsoft.com/en-us/windows/win32/services/service-status-transitions)
- [Service access rights](https://learn.microsoft.com/en-us/windows/win32/services/service-security-and-access-rights)
- [WMIC](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wmic)
- [Windows removed features](https://learn.microsoft.com/en-us/windows/whats-new/removed-features)
- [Tasklist](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist)
