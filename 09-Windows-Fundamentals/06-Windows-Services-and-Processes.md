# 06 — Windows Services & Processes

Module 09 | Section 6/15 | November 30, 2026 | One required +20 question; acceptance pending.

[Module index](README.md) · [Service architecture](Guides/Windows-Service-Architecture.md) · [Process analysis](Guides/Windows-Process-Analysis.md) · [Commands](Tools/07-Service-and-Process-Commands.md) · [Sysinternals](Tools/08-Sysinternals.md) · [Offline explorer](Assets/06-Services-Interactive.html)

## Mandatory answer first

FoxitReaderUpdateService.exe — four published walkthroughs corroborate the exact filename. The source lesson shows AdobeARMservice as a theoretical example, not the required executable answer. No assigned target query, acceptance or earned XP verified.

## Services and SCM

Services are managed background components providing networking, diagnostics, credential-related functions, updates, monitoring or application hosting. Automatic services can run at boot and outlive user logoff. SCM (Service Control Manager, implemented by services.exe) manages installed service configuration and status. Services.msc is an MMC snap-in; sc.exe and PowerShell expose management interfaces. Administrative privileges commonly control service configuration, but actual permissions depend on service/SCM security descriptors. Excessive service configuration or executable write permissions are security risks; review and restrict them. No service configuration changes or privilege escalation required here.

![Original framed service and process panels](Assets/06-Services.svg)

| Service property | Meaning |
|---|---|
| Name | Internal service identifier |
| DisplayName | Human-readable label |
| Description | Purpose |
| Status/State | Running, stopped, paused, pending transition |
| Startup type/StartMode | Automatic, delayed automatic, manual, disabled; drivers can use boot/system modes |
| StartName | Service identity/account |
| PathName | Configured executable command line, potentially arguments |
| ProcessId | PID while running; may share process with other services |

The lesson's "local, network, system services" refers to common service identities rather than three exhaustive service categories. LocalService has limited local privileges and anonymous network credentials, NetworkService limited local privileges and machine identity on network, LocalSystem extensive local privileges and machine identity on network. Other local, domain, virtual and managed service accounts exist. Use minimum required privileges.

| State | Meaning |
|---|---|
| Running | Service operating |
| Stopped | Not running |
| Paused | Paused if supported |
| StartPending | Starting |
| StopPending | Stopping |
| ContinuePending/PausePending | Transitioning |

Manual services can be triggered automatically by dependencies or triggers; delayed automatic services start after ordinary automatic startup scheduling. Critical processes and services must not be stopped for practice. Updates sometimes require restart when in-use components cannot be replaced safely.

## Service enumeration

Original lesson:
~~~powershell
Get-Service | ? {$_.Status -eq "Running"} | select -First 2 | fl
~~~
Expanded:
~~~powershell
Get-Service |
  Where-Object { $_.Status -eq 'Running' } |
  Select-Object -First 2 |
  Format-List
~~~
Get-Service returns service objects; ? aliases Where-Object; $_ current pipeline object; -eq compares; select aliases Select-Object; -First limits; fl aliases Format-List. Supplied historical output: AdobeARMservice (Adobe Acrobat Update Service) Running, no listed dependencies, CanStop true, Win32OwnProcess; Appinfo (Application Information) Running, depends on RpcSs and ProfSvc, CanStop true, sample reports Win32OwnProcess and Win32ShareProcess flags. Both sample entries cannot pause/continue or shutdown through the reported controls. DependentServices are services that depend on this one; ServicesDependedOn are prerequisites. ServiceType can describe own/shared process or driver types. Actual inventory varies.

~~~powershell
Get-CimInstance Win32_Service |
  Where-Object { $_.State -eq 'Running' -and $_.Name -like '*Update*' } |
  Select-Object Name,DisplayName,PathName,StartName,ProcessId
Get-CimInstance Win32_Service -Filter "Name='FoxitReaderUpdateService'" |
  Select-Object Name,DisplayName,State,PathName
~~~
CIM exposes PathName (configured binary command line, not necessarily just the filename), StartName and ProcessId. -like uses wildcard matching; -and requires both conditions. For broader inspection, include DisplayName or PathName in a filter. Verify executable field, not display label. PowerShell 7 Get-Service exposes additional properties compared with Windows PowerShell 5.1; CIM works on both.

~~~cmd
sc.exe query FoxitReaderUpdateService
sc.exe qc FoxitReaderUpdateService
tasklist /svc
~~~
query reads status, qc reads configuration including BINARY_PATH_NAME, tasklist /svc maps processes to services. Use sc.exe explicitly because sc can be a PowerShell alias. These are read-only; run inside authorized assigned host. Example filename FoxitReaderUpdateService.exe, published answer; path and arguments not independently verified.

## Critical Windows processes/components

| Component | Function |
|---|---|
| smss.exe | Session Manager Subsystem; initializes sessions and system startup components |
| csrss.exe | Client Server Runtime Subsystem; critical user-mode Windows subsystem |
| wininit.exe | Windows Start-Up Application; initializes essential system processes in session 0, not merely a legacy wininit.ini processor |
| LogonUI.exe | Interactive sign-in UI |
| lsass.exe | Local Security Authority Subsystem Service, security policy and authentication |
| services.exe | Service Control Manager |
| winlogon.exe | Interactive logon, secure attention sequence, profile/session coordination |
| System | Kernel-mode activity represented by system process |
| System Idle Process | Accounting representation for idle CPU time, not a normal app consuming resources |
| svchost.exe (RPCSS) | Hosts DLL-based services including RPC-related services as configured |
| svchost.exe (DCOM/PnP) | Hosts service groups such as DCOM or Plug and Play as configured |

The source groups critical services/processes together; not all these executables are SCM services. svchost grouping depends on version and configuration. Do not terminate critical processes. An executable name alone is insufficient to establish legitimacy; verify signed publisher, expected path, parent process, identity and behavior.

## Processes and LSASS

A process is a running instance with virtual address space, handles, threads, security token and PID. An executable is an on-disk program; a service is a managed component that may use its own process or share a host. Ordinary apps often terminate without major OS impact but may lose data. A process can run in foreground or background. LSASS enforces local security policy, participates in credential validation and token creation, password changes and security audit generation. Authentication and logon/logoff evidence depends on audit policy and retention, not every event is guaranteed. LSASS memory may contain sensitive authentication material depending on configuration. Protect it with supported LSA protection, Credential Guard where appropriate, patching, restricted administration and endpoint monitoring. Do not dump or extract credentials. No credential-access procedure needed for homework.

~~~powershell
Get-Process | Sort-Object CPU -Descending |
  Select-Object -First 5 Id,ProcessName,CPU,WorkingSet64
Get-CimInstance Win32_Process |
  Select-Object -First 10 Name,ProcessId,ParentProcessId
~~~
CPU is cumulative processor seconds, not instantaneous percentage. WorkingSet64 is resident memory in bytes; not a complete accounting of private memory. Parent PID may be reused; parent may have exited. Correlate creation time. Read-only examples not executed.

## Sysinternals tools

Microsoft's portable administration suite is generally available without conventional installation. Official downloads or Sysinternals Live (\\live.sysinternals.com\tools) are referenced in the source; live execution requires connectivity and trust, may involve local caching, and licenses apply. Prefer approved downloads and verify digital signatures. No tools needed to install for this homework.

| Utility | Purpose |
|---|---|
| Process Explorer | Process tree, identities, handles, DLLs, mapped files |
| Process Monitor | Real-time file, Registry, process/thread and related activity; filters and event capture |
| TCPView | TCP/UDP endpoints and associated processes |
| ProcDump | Diagnostic process dumps for crashes/hangs/resource thresholds |
| PsExec | Authorized remote process administration; can involve SMB and temporary service creation |

Source shows historical ProcDump v9.0 help and -accepteula (accept license automatically). Current help differs by release. The historical switches cover dump types (-mm/-ma/-mp/-mc/-md/-mk), count (-n), time (-s), CPU (-c/-cl/-u), commit memory (-m/-ml), performance counters (-p/-pl), hangs (-h), exception events (-e), debug output (-l), termination (-t), filters (-f/-fx), overwrite (-o), clone (-r/-a), WER (-wer), architecture (-64), wait (-w) and launch (-x). Reference only: consult official help for exact semantics; do not use dump options against security-sensitive processes. Diagnostic dumps may expose private information; approved benign app troubleshooting only. No dump created or PsExec remote command issued.

## Task Manager and Resource Monitor

Task Manager: Ctrl+Shift+Esc; Ctrl+Alt+Del then Task Manager; Start search; taskbar context menu where available; taskmgr in CMD/PowerShell. UI differs by Windows version. Resource Monitor: resmon or link in Performance tab.

| Tab | Function |
|---|---|
| Processes | Apps/background processes, CPU/memory/disk/network/power |
| Performance | CPU, uptime, memory, disk, network, GPU charts |
| App history | Historical resource use for supported apps/current account |
| Startup/Startup apps | Sign-in startup applications and impact (not all boot services) |
| Users | Signed-in sessions and resource usage |
| Details | PID, name, status, user, CPU/memory and optional columns |
| Services | Service name, PID, description, status and Services console link |

Resource Monitor offers deeper CPU, memory, disk and network inspection. Process Explorer provides a parent-child tree, upper process list and lower handle or DLL/mapped-file view; search for handles/DLLs to associate resources with processes. A handle is a reference to an OS object. DLL is a loaded code library; memory-mapped files are not necessarily swapped-out files. Parent-child evidence supports troubleshooting orphaned processes, but process IDs can be reused. Supplied screenshots are described and replaced by original educational visuals, not copied.

## Professional application

For hypothetical UniTrack and ProTrack-MX deployment, distinguish app worker process from OS service, restrict service identity and configuration permissions, monitor approved binaries and dependencies, and investigate abnormal CPU/memory/network behavior. Protect credentials and logs; verify evidence and avoid interrupting production. No actual project changes.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Win32_Service](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-service) · [Get-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service) · [Service accounts](https://learn.microsoft.com/en-us/windows/win32/services/service-user-accounts) · [Service security](https://learn.microsoft.com/en-us/windows/win32/services/service-security-and-access-rights)
- [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) · [Process Explorer](https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer) · [Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) · [TCPView](https://learn.microsoft.com/en-us/sysinternals/downloads/tcpview) · [ProcDump](https://learn.microsoft.com/en-us/sysinternals/downloads/procdump) · [PsExec](https://learn.microsoft.com/en-us/sysinternals/downloads/psexec)
- [LSA protection](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection)
- [HTB free beginner learning](https://www.hackthebox.com/hacker/htb-for-beginners) · [Publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)
Identify one of the non-standard update services running on the host. Submit the full name of the service executable (not the DisplayName) as your answer.

~~~text
FoxitReaderUpdateService.exe
~~~

Explanation: Foxit Reader's updater is a third-party service; the executable filename includes .exe. Internal service name FoxitReaderUpdateService differs from display label Foxit Reader Update Service. Query Win32_Service.PathName or sc.exe qc inside the authorized lab.

Sources: [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals), [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md), [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/), [poushali-m](https://github.com/poushali-m/htb-writeups/blob/main/windows-fundamentals/README.md). All four report the exact executable.

Verification: published candidate corroborated; no live target retrieval, platform acceptance or XP confirmed. Temporary endpoint/password excluded. Eligible free-course publication per HTB guidelines. Next submit, Mark Complete & Next, Section 7.
