# Hypervisors — Type 1, Type 2 and modern architectures

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## What a hypervisor does
A hypervisor manages guest execution, virtual memory and virtual devices. It enables multiple guest kernels to coexist while sharing a host. Hardware virtualization support such as VT-x/AMD-V and second-level address translation may be required. Hypervisors differ in management, isolation design, performance and hardware support.

| Category | Conceptual stack | Examples |
|---|---|---|
| Type 1 | Hardware → hypervisor → guest | Hyper-V, ESXi |
| Type 2 | Hardware → host OS → hosted virtualization product → guest | VirtualBox, Workstation Pro |
| Kernel-integrated | Linux kernel KVM + QEMU/user-space tools | Proxmox VE |

Hyper-V's Windows management OS operates in a root partition; modern hosted products may use platform hypervisor APIs, so textbook categories are approximations.

## Installation paths
Choose one primary supported platform. On Windows, VirtualBox and Workstation are desktop applications; Hyper-V is an optional Windows role/feature for supported editions and hardware; Proxmox VE normally installs as a dedicated server OS, not a Windows desktop app. KVM is Linux kernel infrastructure. Do not install multiple platforms to prove a classification or disable security features.

## Example — readiness inspection
```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object HypervisorPresent
Get-CimInstance Win32_Processor | Select-Object VirtualizationFirmwareEnabled,SecondLevelAddressTranslationExtensions
systeminfo
```

HypervisorPresent indicates Windows sees a hypervisor; processor flags can be hidden/altered under virtualization; systeminfo may report that a hypervisor is detected instead of individual requirements. These are diagnostics, not a guarantee that nested virtualization works. Do not publish full systeminfo because it may expose host details.

## Choice and troubleshooting
For ordinary CLI practice, existing WSL may suffice. For a full OS with independent kernel use a compatible VM. For server orchestration use a dedicated Proxmox lab only when supported. If Hyper-V-backed VirtualBox works but nested extensions do not, record the limitation rather than altering VBS or Docker settings. Keep hypervisor and guest software patched.

## Review
Is Type 1 always faster? No, workloads and configurations vary. Is WSL2 the Hyper-V Manager UI? No. Is KVM a standalone Windows app? No.

## References
- [IBM virtualization](https://www.ibm.com/think/topics/virtualization)
- [Hyper-V overview](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview)
- [Proxmox VE](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [WSL compatibility](https://learn.microsoft.com/en-us/windows/wsl/faq)
