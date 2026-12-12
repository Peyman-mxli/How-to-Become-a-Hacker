# 03 — Virtualization

Module 12 | Section 3/22 | December 12, 2026

[Module index](README.md) · [VirtualBox and virtual disks](Guides/VirtualBox-Virtual-Disk-and-Guest-Lab.md) · [Proxmox and nested virtualization](Guides/Proxmox-Nested-Virtualization-and-Resource-Planning.md) · [Command reference](Tools/03-Virtualization-Commands.md) · [Eight panels](Assets/03-Virtualization.svg) · [Three offline views](Assets/03-Virtualization-Interactive.html)

## Expanded training library

[Open the 25 dedicated topic chapters](Section-03-Virtualization/README.md). Includes separate operating-system guides, all five virtualization types, hypervisors, disks, guest integration and Proxmox topics with practical examples and official references. This is supplemental to the source lesson.

## Learning goals

Understand abstraction, virtual hardware, host and guest roles, resource allocation, virtualization categories, VirtualBox disk formats and Proxmox management. Distinguish an illustrated installation from a required practical task.

## Abstraction and five categories

Virtualization introduces a logical interface between a resource and its consumers. It can improve utilization, provisioning and portability, and is a foundation for many cloud platforms. It does not create unlimited resources or guarantee identical hardware behavior.

| Category | What is abstracted | Example |
|---|---|---|
| Hardware | CPU, RAM, devices and machine state | A Linux guest on a Windows host |
| Application | Application execution or delivery environment | An isolated packaged application |
| Storage | Logical storage from physical devices | A volume presented over pooled disks |
| Data | Access to distributed datasets | A unified query interface without moving every source |
| Network | Logical connectivity and network functions | Virtual switches and isolated networks |

Simulation models system behavior; emulation reproduces an interface or architecture, often translating instructions; virtualization provides virtual resources backed by real ones. These approaches can coexist. Hardware-assisted virtualization can execute much guest code directly on a compatible CPU; device emulation remains common. The source's application compatibility goal is conditional on architecture, OS, licensing and supported devices.

## Virtual machine architecture

Host means the physical system or, in nested contexts, the outer system providing resources. Guest means the environment running inside a VM. A VM represents a computer with virtual hardware and its own guest OS, not merely an OS. A hypervisor manages virtual CPU scheduling, memory and devices. Applications run above the guest OS; virtual hardware sits above the hypervisor and physical hardware.

Type 1/bare-metal and Type 2/hosted are useful conceptual categories. VirtualBox is typically a hosted product; Hyper-V and ESXi are examples commonly classified as Type 1. KVM integrates virtualization into the Linux kernel, with user-space components such as QEMU. Implementations do not always fit a simplistic diagram. vCPU is a scheduled virtual processor, not necessarily a dedicated physical core; assigned RAM and logical disk size are not extra physical capacity.

The source lists eight benefits: workload separation; relative guest independence; mobility and cloning; flexible resource allocation; utilization; rapid provisioning; simplified management; higher availability. Qualifications:
- Guests share hardware, so resource contention, shared storage and hypervisor flaws can affect other guests.
- Guest software can detect virtualization and may impose restrictions.
- Migration requires compatible architecture, configuration, disk/snapshot chains and licensing; copying a running disk file is not a safe universal migration method.
- Dynamic allocations depend on hypervisor features, guest support and workload.
- High availability needs deliberate redundancy, monitoring and recovery, not merely a VM.
- Overhead varies by CPU, I/O, network, configuration and nested layers.

## VirtualBox

Oracle VirtualBox is a desktop virtualization platform. Base package is GPLv3 in the checked 7.2 documentation. The optional Extension Pack has separate personal/educational licensing terms; do not equate open-source base package with unlimited commercial rights. Guest Additions are drivers and utilities installed inside supported guests; Extension Pack installs on the host. Additions improve display integration, pointer handling and optional shared folders/clipboard; integrations can weaken isolation and should be disabled when not needed.

| Format | Meaning |
|---|---|
| VDI | Virtual Disk Image, VirtualBox native virtual disk format |
| VMDK | Virtual Machine Disk, widely used by VMware products |
| VHD | Virtual Hard Disk format |
| ISO | Optical installation-media image, not an ordinary writable VM disk |
| OVF / OVA | Appliance description / packaged appliance |

A dynamic disk grows with use up to its logical limit; a fixed disk preallocates capacity. Both need physical storage. VBoxManage is the host-side management CLI; clonemedium can create another disk in a supported format. Disk conversion does not guarantee OS bootability or convert every part of a VM.

Source Ubuntu installation example (not executed):
```bash
sudo apt install virtualbox virtualbox-ext-pack -y
```

sudo requests elevated rights; apt is the Debian-family package manager; install selects packages; -y accepts ordinary confirmation prompts, not necessarily license prompts. Package availability varies by repository and distribution. The command may change host networking/kernel drivers and install separately licensed code. Inspect package candidates and licensing first. It is not a Windows or WSL installation recipe. On Windows use the official Windows host installer only if genuinely needed.

Source lists USB 2/3, VRDP, disk encryption, PXE and NVMe under Extension Pack. This is release-dependent. Oracle 7.2 documentation identifies VRDP, AES disk image encryption and cloud integration among pack features; the change log explicitly moves NVMe emulation to the base package. USB and PXE capabilities depend on release and adapter configuration; do not infer that every item requires the pack. Source screenshots show 7.1.8, a historical version, not a current version recommendation.

## Proxmox

Proxmox VE is an open-source server virtualization management platform integrating KVM (full VMs) and LXC (Linux system containers), networking, storage and a web interface. Proxmox Backup Server handles backup/recovery; Proxmox Mail Gateway handles email security; these are different products. The source screenshot shows VE 8.4; official downloads now list newer releases (9.3 at retrieval), but use requirements for the chosen version rather than blindly upgrading.

The source demonstrates a Proxmox guest in VirtualBox with at least 4 GB RAM and 2 CPUs. This is an illustrative nested lab allocation, not an enterprise sizing rule. Proxmox requirements specify 2 GB for OS/services plus guest memory for recommended operation, hardware virtualization support for KVM, and further storage-dependent needs. Nested virtualization means a hypervisor running in a VM hosts another layer of guests. The outer hypervisor must expose supported virtualization extensions for inner KVM acceleration. Booting Proxmox alone does not prove nested KVM works.

Installation walkthrough in source: download official VE ISO; create a new VM; allocate RAM/vCPU and dedicated virtual disk; attach ISO; inspect VM configuration; boot graphical installer; review storage/network settings and choose only disposable guest disk; configure credentials; reboot; access the management URL displayed by installer; authenticate with configured root password (typically Linux PAM realm); inspect datacenter/node/storage view. These are described steps, not executed evidence. Proxmox ISO installer partitions selected disks; never boot and install it onto a personal physical Windows disk for this exercise. Management access commonly uses HTTPS port 8006; keep it private and verify the certificate identity. Nested guests are managed inside Proxmox, not separately created as VirtualBox VMs. NAT may prevent direct host-to-guest dashboard access; plan an appropriate isolated connection rather than exposing the management service publicly.

## Existing Windows environment

WSL 2 depends on Windows virtualization infrastructure; Docker Desktop may also depend on it. Oracle documents Hyper-V-backed operation and nested virtualization features, while Microsoft warns that third-party hypervisor compatibility remains conditional. Do not assume nested KVM will work on a Windows host running Hyper-V-backed VirtualBox. Do not disable Hyper-V, Memory Integrity or other security features for this optional demonstration. Start with read-only readiness checks in the companion guide. No new purchase, installation or host configuration required for this conceptual lesson.

## Status

Section 3/22, +10 displayed. No explicit graded question or required practical in supplied text. Optional installation examples and supplemental exercises documented only; no actual VM creation, download, installation, BIOS change, nested KVM or dashboard access verified. Next: Mark Complete & Next and actual Section 4/22.

## References (checked December 12, 2026)
- [Oracle VirtualBox 7.2 introduction](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html)
- [Installation](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html)
- [Guest Additions](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/guestadditions.html)
- [Virtual machine settings](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
- [Extension pack](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/configuring-virtualbox.html)
- [7.2 change log](https://docs.oracle.com/en/virtualization/virtualbox/7.2/relnotes/ChangeLog.html)
- [VBoxManage](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html)
- [Nested virtualization and Hyper-V](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/AdvancedTopics.html)
- [Oracle licensing FAQ](https://github.com/VirtualBox/virtualbox-website/blob/main/wiki/Licensing_FAQ.md)
- [Proxmox VE overview](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [Proxmox requirements](https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements)
- [Proxmox downloads](https://proxmox.com/en/downloads/)
- [Microsoft WSL FAQ](https://learn.microsoft.com/en-us/windows/wsl/faq)
- [WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)
