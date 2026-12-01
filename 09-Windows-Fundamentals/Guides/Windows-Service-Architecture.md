# Windows service architecture

[Lesson](../06-Windows-Services-and-Processes.md) · [Microsoft service accounts](https://learn.microsoft.com/en-us/windows/win32/services/service-user-accounts) · [Service security](https://learn.microsoft.com/en-us/windows/win32/services/service-security-and-access-rights)

SCM manages service configuration and lifecycle. services.msc, sc.exe and PowerShell query the same underlying service infrastructure. Running/stopped/paused and pending states differ from startup policy (automatic, delayed, manual, disabled). Manual can be trigger-started. Own-process vs shared-process services differ; multiple services may share svchost.exe. Account identities LocalSystem (extensive local privilege), LocalService (limited local, anonymous network), NetworkService (limited local, machine network identity) are not exhaustive categories. Use least privilege. Name, DisplayName, executable PathName, StartName and PID are distinct. Dependencies express required components and dependents. Service ACL and filesystem ACL are separate; inspect authorized configuration and restrict changes. Do not interrupt critical services.

~~~powershell
Get-Service -Name Appinfo | Format-List Name,Status,DependentServices,ServicesDependedOn
Get-CimInstance Win32_Service | Select-Object Name,State,StartMode,StartName,PathName,ProcessId
~~~
Read-only examples, no live execution. No installation.
