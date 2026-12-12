# Section 03 — Virtualization: Expanded Learning Library

[Original Section 3 lesson](../03-Virtualization.md) · [Module index](../README.md) · [Portfolio](../../README.md)

This English-only library expands the actual HTB Virtualization lesson into 25 independent chapters in eight topic groups. It was explicitly requested by the learner on December 12, 2026. Source concepts are supplemented with original examples, official documentation, installation/usage workflows, command meanings, prerequisites, troubleshooting and review. Linux/Ubuntu, Kali, Windows Server and WSL are separate guides; each of the five virtualization types has its own directory and dedicated explanation. Extra platform-specific material is supplemental, not a claim that HTB requires every product to be installed.

## Learning order

1. Read virtualization fundamentals for the vocabulary and architecture.
2. Read the five types in sequence: hardware, application, storage, data and network.
3. Study operating systems and choose the simplest appropriate environment.
4. Compare desktop hypervisors, virtual disks and integrations.
5. Learn Proxmox products, KVM/LXC and nested virtualization.
6. Review laptop readiness before attempting any actual installation.

## Library index

### Operating systems

- [Linux and Ubuntu](01-Operating-Systems/01-Linux-and-Ubuntu/README.md)
- [Kali Linux](01-Operating-Systems/02-Kali-Linux/README.md)
- [Windows Server](01-Operating-Systems/03-Windows-Server/README.md)
- [WSL2](01-Operating-Systems/04-WSL2/README.md)

### Five types of virtualization

- [Hardware](02-Five-Types-of-Virtualization/01-Hardware/README.md)
- [Application](02-Five-Types-of-Virtualization/02-Application/README.md)
- [Storage](02-Five-Types-of-Virtualization/03-Storage/README.md)
- [Data](02-Five-Types-of-Virtualization/04-Data/README.md)
- [Network](02-Five-Types-of-Virtualization/05-Network/README.md)

### Virtualization fundamentals

- [Abstraction Emulation and Simulation](03-Virtualization-Fundamentals/01-Abstraction-Emulation-and-Simulation/README.md)
- [VM Host Guest and Resources](03-Virtualization-Fundamentals/02-VM-Host-Guest-and-Resources/README.md)
- [Hypervisors Type 1 and Type 2](03-Virtualization-Fundamentals/03-Hypervisors-Type-1-and-Type-2/README.md)

### Desktop hypervisors

- [VirtualBox](04-Desktop-Hypervisors/01-VirtualBox/README.md)
- [VMware Workstation Pro](04-Desktop-Hypervisors/02-VMware-Workstation-Pro/README.md)
- [Hyper V](04-Desktop-Hypervisors/03-Hyper-V/README.md)

### Virtual disks and integration

- [VDI VMDK VHD ISO](05-Virtual-Disk-and-Integration/01-VDI-VMDK-VHD-ISO/README.md)
- [Guest Additions](05-Virtual-Disk-and-Integration/02-Guest-Additions/README.md)
- [Extension Pack and Features](05-Virtual-Disk-and-Integration/03-Extension-Pack-and-Features/README.md)

### Proxmox products

- [Proxmox VE](06-Proxmox-Platform/01-Proxmox-VE/README.md)
- [Proxmox Backup Server](06-Proxmox-Platform/02-Proxmox-Backup-Server/README.md)
- [Proxmox Mail Gateway](06-Proxmox-Platform/03-Proxmox-Mail-Gateway/README.md)

### KVM, LXC and nested virtualization

- [KVM](07-KVM-LXC-and-Nested/01-KVM/README.md)
- [LXC](07-KVM-LXC-and-Nested/02-LXC/README.md)
- [Nested Virtualization](07-KVM-LXC-and-Nested/03-Nested-Virtualization/README.md)

### Practical lab planning

- [Windows Laptop Readiness](08-Practical-Lab-Planning/01-Windows-Laptop-Readiness/README.md)

## Installation and practice policy

Use official sources, verify media and actual requirements, preserve host data, use dedicated virtual disks, private lab networks and resource budgets. Windows Server evaluation is time-limited; VirtualBox Extension Pack has separate license terms; free software and subscriptions are different. No purchase is required by this expansion. Do not disable Windows security features, destroy existing WSL/Docker data, change production networking or create publicly accessible management services merely to run an optional exercise.

Examples include local Linux commands, Windows Server role inventory, WSL readiness, Docker hello-world, storage inspection, a Python in-memory SQL view analogy, isolated virtual networking, hypervisor inventory, virtual disk conversion, nested capacity planning, and Proxmox/PBS/PMG workflows. Some workflows are conditional on installed supported software and sufficient resources; the data virtualization example is a local illustration, not a distributed federation deployment. All expected outputs are illustrative. No installation or execution was performed on the learner's computer and no live nested virtualization compatibility was verified.

## Evidence

25 new topic guides; one library index. Existing lesson, original guides and learning aids remain intact. The expanded library adds depth without incrementing the HTB section count. The next actual section remains Section 4/22.
