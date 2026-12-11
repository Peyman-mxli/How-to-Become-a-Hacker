# Remote service administration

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

## References (Microsoft Learn, checked December 10, 2026)
- [Managing services](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-services?view=powershell-7.6)
- [Get-Service 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service?view=powershell-5.1)
- [Get-Service 7.6](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service?view=powershell-7.6)
- [Set-Service 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/set-service?view=powershell-5.1)
- [Remove-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-service?view=powershell-7.6)
- [Service user accounts](https://learn.microsoft.com/en-us/windows/win32/services/service-user-accounts)
- [Invoke-Command 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/invoke-command?view=powershell-5.1)
- [Remote requirements](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_remote_requirements?view=powershell-5.1)
