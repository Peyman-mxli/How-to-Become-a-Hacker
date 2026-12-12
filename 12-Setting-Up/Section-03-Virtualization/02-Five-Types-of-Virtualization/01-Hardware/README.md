# Type 1 of 5 — Hardware virtualization

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## Definition
Hardware virtualization abstracts a physical computer's processors, memory, storage controllers and network devices into virtual hardware. A hypervisor schedules guests and mediates device access. A guest runs its own kernel and applications, usually using compatible CPU virtualization extensions (Intel VT-x/AMD-V). It is the foundation of full virtual machines.

## Mechanism
Physical CPU and RAM → hypervisor → virtual CPU, virtual memory and devices → guest OS → application. Guest privileged instructions are controlled by the virtualization layer; second-level address translation helps map guest memory; virtual devices can be emulated or paravirtualized. vCPU is scheduled time, not an exclusive core. Virtual disk logical capacity is backed by physical storage; multiple guests contend for resources.

## Install and use
Install a supported desktop hypervisor on the host, not inside the guest. For Windows, use official VirtualBox Windows installer or supported Hyper-V when edition/requirements allow; see dedicated chapters. Create a disposable Ubuntu VM with official ISO and a virtual disk; example 2 vCPU, 4 GiB, 30 GiB, subject to actual capacity. Use disconnected network or approved NAT; do not attach physical disks. Verify guest and shut down normally.

## Example lab
Inside an already existing Linux guest:
```bash
lscpu
free -h
lsblk
ip -br addr
```

lscpu summarizes exposed CPU; free reports guest memory; lsblk lists block devices and sizes; ip lists interfaces. Compare with host resource readings from the Hypervisor chapter. A guest may show fewer CPUs/RAM and a different disk layout. Virtualization may be detectable. No need to create a second guest to understand the mechanism.

## Use cases and limits
Cloud instances, cross-OS testing, snapshots and isolated training. Overhead, guest compatibility, licensing, contention and hypervisor vulnerabilities still matter. Guest isolation is conditional; network mode and shared folders may weaken it. VM cloning and snapshots require managing identities and disk chains. High availability requires separate design.

## Review
Does hardware virtualization create physical RAM? No. Does a VM run without any host resources? No. Is hardware virtualization the same as simulation? No; simulation models behavior, while a VM offers usable virtual resources.

## Official references
- [IBM virtualization overview](https://www.ibm.com/think/topics/virtualization)
- [Oracle VirtualBox architecture](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html)
- [Ubuntu VirtualBox tutorial](https://ubuntu.com/tutorials/how-to-run-ubuntu-desktop-on-a-virtual-machine-using-virtualbox)
