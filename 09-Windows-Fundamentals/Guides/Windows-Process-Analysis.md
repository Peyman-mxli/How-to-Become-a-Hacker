# Windows process analysis

[Lesson](../06-Windows-Services-and-Processes.md) · [Process Explorer](https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer)

Executable = program on disk; process = running instance (PID, threads, virtual memory, token, handles); service = managed background component. Service may share process. Critical components smss, csrss, wininit, LogonUI, lsass, services, winlogon, System and svchost serve different roles; not all are services. System Idle Process represents unused CPU capacity. Never stop critical components for practice. LSASS participates in authentication and security policy; protect sensitive memory with supported LSA protection and Credential Guard, audit and restrict access. No credential collection.

Task Manager Ctrl+Shift+Esc or taskmgr; Processes, Performance, App history, Startup apps, Users, Details, Services. Resource Monitor resmon gives CPU/memory/disk/network detail. Process Explorer tree, handles and loaded DLL/mapped-file views help establish parent/child and resource ownership. PID reuse and exited parents complicate inference. Verify publisher, path, time, identity and behavior instead of assuming filename proves legitimacy.

~~~powershell
Get-Process | Sort-Object CPU -Descending | Select-Object -First 5 Id,ProcessName,CPU,WorkingSet64
Get-CimInstance Win32_Process | Select-Object -First 10 Name,ProcessId,ParentProcessId
~~~
CPU is cumulative seconds; WorkingSet64 is bytes. No live commands or changes. For hypothetical project services, monitor resource trends and restrict configuration.
