# Nested virtualization — virtual machines inside a virtual machine

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. All procedures and expected outputs are unexecuted examples for authorized disposable environments. No purchase or change to the learner's computer is required.

## Layer model
L0 physical host/outer hypervisor → L1 VM running a hypervisor such as Proxmox → L2 inner VM. L1 requires virtualization extensions exposed by L0 for accelerated L2 execution. L1 consumes part of physical capacity; L2 consumes part of L1 capacity, not extra host capacity. WSL2 and Docker may use the Windows hypervisor infrastructure, so third-party nested support must be checked in the actual configuration.

## Setup gate
Confirm actual host architecture, supported nested extensions, installed hypervisor release, compatibility with existing security/WSL/Docker, RAM/disk headroom, and private network. With new disposable outer VM powered off, VirtualBox settings may allow Enable Nested VT-x/AMD-V under System/Processor. Only use supported option if available. Do not switch off VBS, Hyper-V or Memory Integrity to make it selectable. Then install Proxmox using its separate chapter. If L1 boots but L2 cannot run with acceleration, document and stop.

## Read-only tests
Windows host:
```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object HypervisorPresent,TotalPhysicalMemory
wsl --list --verbose
```

Inside already installed Proxmox guest:
```bash
lscpu
test -c /dev/kvm && echo "KVM device present"
qm list
```

These show environment, device presence and inventory. Do not confuse any one result with proven L2 success. Actual verification requires booting a benign inner guest under supported configuration, then checking expected guest OS and clean shutdown. No such test has been performed.

## Capacity example
16 GiB physical budget minus 8 GiB Windows/WSL/Docker reserve minus 4 GiB L1 = 4 GiB arithmetic unallocated. Inside L1, reserve 2 GiB for Proxmox services, allocate 1 GiB to tiny L2 and leave 1 GiB arithmetic headroom. Real overhead and workload peaks differ; sample only. Avoid heavy simultaneous guests. Never allocate all host RAM to a VM.

## Troubleshooting
L1 dashboard inaccessible: network configuration, not necessarily nested CPU issue. L2 launch fails: check supported nested extensions rather than changing host security. Inner workload slow: nested I/O/CPU overhead and memory pressure. LXC functioning: shared-kernel path, not proof of KVM. Shut down L2 before L1.

## Official references
- [Oracle VM settings](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
- [Proxmox hardware requirements](https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements)
- [Microsoft WSL FAQ](https://learn.microsoft.com/en-us/windows/wsl/faq)
- [Docker Desktop Windows FAQ](https://docs.docker.com/desktop/troubleshoot-and-support/faqs/windowsfaqs/)
