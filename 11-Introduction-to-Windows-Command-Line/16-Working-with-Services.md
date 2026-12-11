# 16 — Working with Services

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](15-Finding-and-Filtering-Content.md)

## Windows services and processes

The supplied lesson shifts from enumeration to administrator-led incident triage. A user reports a transient window, security alerts and sluggish performance; these observations are symptoms, not proof of compromise. The Service Control Manager manages registered services. Services often operate without interactive UI, but may share a process, run in a dedicated process, spawn additional processes, or have per-user instances. Processes are running program instances with address spaces and resources. The course's Local Services, Network Services and System Services terminology is best understood in the context of service execution identities: LocalService, NetworkService and LocalSystem are built-in accounts, not an exhaustive classification of services. LocalService has limited local privileges and typically anonymous network access; NetworkService has limited local privileges and uses machine credentials remotely; LocalSystem is highly privileged locally and uses machine credentials remotely. Services may use other approved accounts.

### Discover service commands

```powershell
Get-Help *-Service
Get-Command -Module Microsoft.PowerShell.Management -Name '*-Service'
Get-Help Get-Service -Examples
```

| Cmdlet | Purpose |
|---|---|
| Get-Service | Retrieve service state/identity |
| New-Service | Register a service |
| Start-Service | Request service start |
| Stop-Service | Request service stop |
| Restart-Service | Request stop/start |
| Suspend-Service | Pause supported service |
| Resume-Service | Continue paused supported service |
| Set-Service | Change supported configuration/state |
| Remove-Service | Remove registration, introduced PowerShell 6.0 |

Inventory is distinct from modification. Changes require applicable service access rights; an elevated administrator token is commonly needed but not a guarantee of rights on protected services. Delegated service permissions can allow narrowly scoped actions without full administrator access. No service creation, removal, disabling, permission change or remote modification is required for this section.

## State, startup and inventory

Running, Stopped and Paused describe common current states; pending transitions also exist. Automatic starts according to configuration at boot, Automatic (Delayed Start) starts later, Manual allows on-demand or triggered startup, Disabled blocks normal start. Current state and startup configuration are independent. A stopped service is not necessarily disabled; a running service can have its configuration changed without immediately stopping it.

```powershell
Get-Service | Format-Table DisplayName,Status
Get-Service | Measure-Object
Get-Service | Where-Object Status -eq Running | Select-Object Name,DisplayName,Status
Get-Service -Name Spooler | Select-Object Name,DisplayName,Status,StartType
Get-Service -Name Spooler -DependentServices
```

Name is the registered service identifier; DisplayName is the friendly label. Use the identifier for precise queries. The lesson's sample count of 321 services is historical illustrative output. The listed Adobe, OpenVPN, AppX, audio, BitLocker and filtering services are examples, not a new inventory. Measure-Object counts returned objects, not necessarily every registered service if access is limited. Format-Table is the presentation step. Startup information depends on shell version and service type. CanStop is not evidence of permission to stop a service.

## Source scenario — defensive service triage

The lesson filters Defender-related display names and presents four example service records: firewall (mpssvc), endpoint detection (Sense), network inspection (WdNisSvc) and antivirus (WinDefend). In the illustrative initial output, WinDefend and Sense are stopped; firewall and network inspection are running. The source then requests restoration of the antivirus service and verifies that WinDefend reports Running. Starting a protective service is a restoration action, not proof of full recovery. Use authorized, documented remediation, check actual product health and policies, and escalate suspected compromise. A failure may reflect protected-service configuration, tamper protection, disabled startup, dependency problems or permissions; do not bypass controls.

The source also presents an unexpected friendly name on the print spooler, then stops it and changes startup to Disabled as a containment illustration. An unexpected display name warrants investigation; it does not itself establish malicious activity. In actual operations, record baseline state, service identity, dependencies, business impact and incident evidence before an approved change. Do not reproduce containment changes on the current lab or production services just to practice. Source command success must be checked with a separate service query; no console output alone is not sufficient. The quoted malicious-content parser error is not a general indicator of service command success.

### Conceptual lifecycle syntax (not executed)

Start-Service requests start; Stop-Service requests stop; Restart-Service cycles an existing service; Suspend-Service and Resume-Service depend on service support. Set-Service -StartupType changes configured startup, and Set-Service -Status changes state where supported. The following uses a fictional approved test service and only previews changes, not a real service:

```powershell
Start-Service -Name "ExampleTrainingService" -WhatIf
Stop-Service -Name "ExampleTrainingService" -WhatIf
Set-Service -Name "ExampleTrainingService" -StartupType Manual -WhatIf
```

These commands are syntax illustrations, not an assertion that the fictional service exists. For a real authorized change, identify the service first, record existing state and configuration, obtain approval, verify dependencies, make the minimum change, requery and confirm functional health. Restore the approved baseline when appropriate. The course mentions removal via sc.exe on Windows PowerShell 5.1; deletion is destructive and not needed here. Remove-Service was introduced in PowerShell 6.0, not 7 specifically. Windows PowerShell 5.1 lacks it. The sc alias in Windows PowerShell can refer to Set-Content rather than the native executable. Service misconfiguration can increase privilege and persistence risks; review permissions and configuration through approved security management, without exploitation.

## Remote service administration

The source demonstrates a domain-controller service listing, filtering remote Running services, and querying two hosts through Invoke-Command. The examples are not evidence of access to other hosts. Domain membership does not guarantee remote access.

```powershell
# Windows PowerShell 5.1 only; fictional authorized host
Get-Service -ComputerName "LabServer01"
Get-Service -ComputerName "LabServer01" | Where-Object Status -eq Running

# PowerShell remoting example; fictional authorized host
Invoke-Command -ComputerName "LabServer01" -ScriptBlock { Get-Service -Name "Spooler" }
```

Get-Service -ComputerName in Windows PowerShell 5.1 uses remote service-management mechanisms rather than WinRM PowerShell remoting. Starting in PowerShell 6.0, this parameter is absent from the service cmdlets. Invoke-Command -ComputerName uses a PowerShell remoting endpoint (typically WSMan/WinRM), requiring connectivity, configuration and authorization. -ComputerName accepts a list; -ScriptBlock encloses commands executed on the remote endpoint. Results commonly include PSComputerName and may be deserialized representations, not live local service-controller objects. The supplied source describes querying UserManager in its prose but actually queries the antivirus service in its example; the latter is what its example demonstrates. No remote query or remoting configuration change has been performed.

## Assessment and optional practice

All three conceptual responses supplied privately, 90 available question XP, platform acceptance not yet confirmed. Section 16 progression is evidenced, not independent proof of all earlier responses. No mandatory live practical in source. Optional read-only local examples: Get-Service | Measure-Object; Get-Service | Select-Object -First 5 Name,Status; Get-Command Get-Service. No service modifications, remote commands, service-permission changes, new SSH connection, installation, exploitation or persistence performed by learner in this section. Next topic: Windows Registry. Public notes omit exact assessment responses and temporary endpoints/credentials.

## Learning aids

![Eight original panels](Assets/16-Working-with-Services.svg)

- [Service lifecycle](Guides/PowerShell-Service-Lifecycle-and-Triage.md)
- [Remote service queries](Guides/PowerShell-Remote-Service-Administration.md)
- [Command reference](Tools/16-Service-Commands.md)
- [Three offline views](Assets/16-Services-Interactive.html) — browser runtime not tested.

## References (Microsoft Learn, checked December 10, 2026)
- [Managing services](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-services?view=powershell-7.6)
- [Get-Service 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service?view=powershell-5.1)
- [Get-Service 7.6](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service?view=powershell-7.6)
- [Set-Service 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/set-service?view=powershell-5.1)
- [Remove-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-service?view=powershell-7.6)
- [Service user accounts](https://learn.microsoft.com/en-us/windows/win32/services/service-user-accounts)
- [Invoke-Command 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/invoke-command?view=powershell-5.1)
- [Remote requirements](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_remote_requirements?view=powershell-5.1)
