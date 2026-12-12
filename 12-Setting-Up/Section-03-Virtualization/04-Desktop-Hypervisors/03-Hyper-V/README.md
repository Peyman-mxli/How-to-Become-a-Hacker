# Microsoft Hyper-V — Windows virtualization platform

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## What it is
Hyper-V is Microsoft's hypervisor with management through the Windows root partition and tools such as Hyper-V Manager or PowerShell. It supports virtual processors, memory, VHDX disks and virtual switches. Windows Server offers Hyper-V as a role; supported Windows 11 Pro/Enterprise/Education editions offer the full feature. Windows Home can use WSL2 virtualization without offering the full Hyper-V role. Verify actual edition rather than guessing.

## Installation and compatibility
Read Microsoft hardware and edition requirements; check Windows edition and HypervisorPresent. If Hyper-V is already active for WSL or another feature, do not assume the full manager is installed. If genuinely needed and supported, use Turn Windows features on or off → Hyper-V, review required restart and administrator consent. Microsoft also documents Enable-WindowsOptionalFeature for supported Windows client editions; do not run blindly in an existing system. Use a supported configuration and preserve security.

## Working example
On a system already configured with Hyper-V management cmdlets:
```powershell
Get-Command Get-VM -ErrorAction SilentlyContinue
Get-VM | Select-Object Name,State,MemoryAssigned
Get-VMSwitch | Select-Object Name,SwitchType
```

Get-VM inventories guests, MemoryAssigned is bytes; Get-VMSwitch lists virtual switch types. If cmdlets unavailable, stop and use applicable documentation. No change is made. Empty output is expected when no VMs exist. A management permission error is not proof a hypervisor is absent.

## First guest workflow
Hyper-V Manager → New Virtual Machine → name/location → supported generation (UEFI Generation 2 for compatible modern guests) → memory → private/internal switch or disconnected → new VHDX → verified ISO → review → start. Use guest compatibility guidance; do not attach physical disks. Verify within guest, shut down normally. Internal switch permits host/guest communications; private switch connects guests only by default; external switch connects physical network and requires approval.

## Troubleshooting and review
Manager missing may indicate unsupported edition or feature absent. Guest boot failure may be generation/secure boot template mismatch; follow guest-specific supported settings without disabling host protections. Hyper-V can be active when its management role is absent. A checkpoint is not an independent backup.

## References
- [Hyper-V overview](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview)
- [Install Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/Install-Hyper-V)
- [Hardware requirements](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/host-hardware-requirements)
