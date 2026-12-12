# Windows Server — roles, installation and administration

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## What it is
Windows Server is Microsoft's server operating system family. Unlike a typical Windows desktop, it is designed to deliver managed services, such as identity (AD DS), DNS, DHCP, file sharing, IIS web service and Hyper-V. Roles provide a major server capability; features support roles or general administration. A domain controller is a server configured with AD DS, not every Windows Server VM. AD stores directory objects and supports centralized identity; DNS is essential to domain discovery.

## Editions and licensing
Standard and Datacenter editions differ in virtualization and feature rights. Microsoft provides a Windows Server 2025 evaluation image for 180 days, not a perpetual free production license. Review terms and current download availability; do not bypass activation. Server Core lacks much of the desktop shell; Desktop Experience supplies graphical management. Modern installations cannot switch between those choices without a new install.

## Installation as a disposable VM
1. Download official evaluation ISO; review version, license, architecture and Microsoft hardware requirements.
2. Verify file checksum if Microsoft provides a trusted reference; check host free RAM and storage. For a learning Desktop Experience guest, 2 vCPU, 4 GiB RAM, 60 GiB dynamic disk are illustrative allocations, not universal minimums. Prefer one VM at a time on a 16 GB-class host.
3. Create new Windows Server VM; attach ISO and dedicated disk; use private network or disconnect. Do not attach host disk. Review supported hypervisor/guest compatibility.
4. Boot Setup; choose language and evaluation edition with Desktop Experience if GUI learning desired, or Core for CLI. Select custom installation on the virtual disk only. Finish setup, set strong unique Administrator password and keep it private.
5. Reboot, detach ISO, sign in. Install official updates when approved network access is available. Verify license/expiry, name, OS and resources; optionally create clean snapshot. Do not configure AD, remote access or disable firewall just to finish this introductory lesson.

## PowerShell administration exercise
```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version
Get-CimInstance Win32_ComputerSystem | Select-Object Domain,PartOfDomain
Get-WindowsFeature | Where-Object Installed | Select-Object Name,DisplayName
Get-Service | Select-Object -First 5 Name,Status
Get-NetIPConfiguration
Get-Date -Format o
```

- CIM retrieves OS and computer-system objects; Select-Object projects only named properties. PartOfDomain is Boolean; Domain may be workgroup or domain depending on state.
- Get-WindowsFeature queries ServerManager role/feature inventory on supported Windows Server editions; Where-Object Installed selects installed entries; no roles installed.
- Get-Service lists service status, not intended desired state. -First 5 limits displayed entries.
- Get-NetIPConfiguration lists interface configuration; Get-Date -Format o emits round-trip timestamp.
Expected: OS caption including Server version, machine membership status, installed features, five service entries and network metadata. Actual values differ. Avoid publishing private identifiers.

## Practical learning use cases
An isolated domain lab can later teach AD users, groups, DNS and policy; separate approved instructions are needed for AD DS promotion. A standalone guest can teach Windows event logs, roles and service administration without domain changes. Server Core provides PowerShell, sconfig and remote management when configured; it is not a different OS family. Keep remote management private.

## Troubleshooting
Missing GUI: likely Core choice, not broken setup; reinstall disposable VM with Desktop Experience if desired. Setup won't start: inspect architecture, ISO, firmware and resources. Role cmdlet missing: confirm server edition and ServerManager availability. Slow guest: check actual CPU/RAM/storage and reduce other workloads. Never relax host security merely for a nested lab.

## Review
Windows Server vs Windows 11? Server roles vs client-focused OS. AD DS vs Windows Server? AD DS is a role. Free evaluation vs licensed production? Evaluation expires and has usage terms.

## Official references
- [Windows Server overview](https://learn.microsoft.com/en-us/windows-server/get-started/overview)
- [Evaluation download](https://www.microsoft.com/en-us/evalcenter/download-windows-server-2025)
- [Installation](https://learn.microsoft.com/en-us/windows-server/get-started/install-windows-server)
- [Hardware requirements](https://learn.microsoft.com/en-us/windows-server/get-started/hardware-requirements)
- [Core vs Desktop Experience](https://learn.microsoft.com/windows-server/get-started/install-options-server-core-desktop-experience)
