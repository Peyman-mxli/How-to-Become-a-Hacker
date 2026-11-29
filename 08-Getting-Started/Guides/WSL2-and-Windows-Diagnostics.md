# WSL2 and Windows diagnostics

[Lesson](../02-Getting-Started-with-a-Pentest-Distro.md). WSL2 runs Linux kernel in managed lightweight VM. Windows integration enables file/executable interoperability; not equivalent to isolated dedicated assessment workstation. WSL networking may use NAT or mirrored modes depending on settings/version. WSLg supports GUI where available. Dedicated VM offers independent guest disk, explicit virtual adapters, snapshots and controllable integrations. Do not use WSL as strong sandbox for untrusted code. [Microsoft versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions/), [FAQ](https://learn.microsoft.com/en-us/windows/wsl/faq), [networking](https://learn.microsoft.com/en-us/windows/wsl/networking), [interop](https://learn.microsoft.com/en-us/windows/dev-environment/wsl-interop).

Read-only PowerShell:
```powershell
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, CsTotalPhysicalMemory
[math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB, 2)
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors, VirtualizationFirmwareEnabled
wsl -l -v
```
Pipe passes objects; Select-Object filters properties; CIM classes report memory/CPU; 1GB is binary unit; -l lists, -v shows state/version. Task Manager Performance CPU virtualization indicator is useful; no actual host details measured. Ubuntu already installed in learner workflow; `wsl -d Ubuntu` launches named distro, not installation; name may differ. Inside Linux: `cat /etc/os-release`, `uname -r`, `whoami`, `pwd`, `free -h`, `df -h`, `ip -br addr`, `ip route`, `command -v curl`; OS, kernel, user, directory, memory, disk, interfaces, routes and tool path respectively. Human readable -h; brief -br. If WSL missing or virtualization error, consult https://learn.microsoft.com/en-us/windows/wsl/install and current troubleshooting docs only if necessary; do not reset/unregister distro or disable security controls. No new installation. Use current WSL for UniTrack and ProTrack-MX CLI; dedicated lab if isolation required.