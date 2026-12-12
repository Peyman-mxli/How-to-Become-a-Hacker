# Virtual machines, hosts, guests and virtual hardware

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## Architecture
A host provides physical resources; a guest is a VM's operating system and execution environment; a VM is a virtual computer including firmware, CPU, RAM, virtual devices and disks. A hypervisor mediates resources and isolation. Applications make system calls to the guest kernel; virtual device access is handled by the virtualization layer. NIC stands for network interface controller; vNIC is its virtual counterpart. CPU executes instructions, RAM stores working memory, disk persists data, network interfaces transfer packets.

## Resource behavior
| Resource | Host view | Guest view |
|---|---|---|
| CPU | Scheduler and logical processors | vCPU count and execution time |
| RAM | Physical memory plus overhead | Assigned guest memory |
| Disk | Image files and storage pool | Block device logical capacity |
| NIC | Physical adapter, host switching | Virtual adapter, MAC and IP |

Benefits: isolation, relative OS independence, provisioning, portability, flexible resource allocation, utilization, centralized management and potential availability. Limitations: CPU/I/O contention, shared failure domains, compatibility, licensing, hypervisor vulnerabilities and storage growth. High availability needs redundant hosts/storage or recovery; cloning a running image is not automatically safe. Guest tools and hypervisor configurations can expose VM presence.

## Setup example
Create one new guest using official OS ISO on a supported hypervisor, dedicated dynamic disk, verified capacity and private networking. Save a clean snapshot after guest installation only if needed. Allocate illustrative 2 vCPU and 4 GiB to an Ubuntu guest on a machine with sufficient RAM. Do not interpret this as required minimum or guarantee.

## Lab — compare physical and virtual resources
Host Windows PowerShell:
```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory,NumberOfLogicalProcessors,HypervisorPresent
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors
```

Guest Linux:
```bash
lscpu
free -h
lsblk
ip -br link
```

CIM reports host properties; memory bytes are not directly GiB (divide by 1024^3). lscpu lists CPU characteristics; free -h reports guest memory; lsblk shows devices; ip -br link summarizes link status. Compare totals rather than assuming guest sees exact physical hardware. The VM's RAM is part of the host's budget. Expected values differ. Do not create more guests merely to reach resource limits.

## Troubleshooting
Guest freezes: inspect host memory/disk pressure first. Disk logical size differs from image size: dynamic allocation. Guest network address differs: virtual NIC and network mode. A snapshot is a restore point dependent on backing storage, not an independent backup.

## Review
Can two vCPUs share a core? Yes. Is a VM only an OS? No. Is availability guaranteed by virtualization? No.

## References
- [IBM virtual machines](https://www.ibm.com/think/topics/virtual-machines)
- [Oracle VM settings](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
