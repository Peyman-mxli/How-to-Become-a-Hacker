# VMware Workstation Pro — desktop virtualization alternative

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## Purpose and licensing
Workstation Pro is a desktop virtualization product for supported Windows/Linux hosts. It manages virtual hardware, disk images, snapshots and virtual networking. VMware's official November 2024 announcement made Workstation and Fusion free for all users; check current vendor terms and download/account requirements. This is not a claim every enterprise VMware product is free. Fusion is the macOS counterpart; ESXi is a different server hypervisor.

## Installation
1. Verify supported Windows host, processor, memory and disk. Keep WSL/Docker and Windows security configuration intact.
2. Use Broadcom Support Portal official download route. Sign in if required; review current license and publisher signature before launching installer.
3. Run appropriate host installer, review virtual networking components and restart requirements. Do not install both Workstation and VirtualBox just for comparison.
4. Open manager, create a new guest using verified OS ISO; assign modest resources and new VMDK, choose private or NAT networking as needed. Review disk before install.
5. Install guest OS and approved VMware Tools/open-vm-tools if appropriate for supported guest. Avoid clipboard and shared folders for untrusted workloads.

## Working example
In an existing Linux guest use cat /etc/os-release, uname -r, lsblk and ip -br addr. These show guest OS, kernel, virtual disks and adapters. In Workstation inspect the VM settings and snapshot manager; shut down normally. A snapshot does not back up the host or guarantee recovery. Do not convert a valuable VMDK without independent backup and checking snapshot chains.

## Choosing between Workstation and VirtualBox
Use actual host compatibility, guest needs, existing tooling and maintenance rather than outdated price claims. VirtualBox uses VDI by default, VMware commonly VMDK; format support does not imply every appliance is portable. If Hyper-V compatibility affects performance or nested features, defer optional nested practice rather than disabling protections.

## Troubleshooting
Installer missing: verify vendor account/download route. Guest slow: reduce concurrent load. Disk locked: shut down guest and use supported export/clone tools, never force unlock. Network unreachable: check intended virtual network and firewall, do not bridge indiscriminately.

## References
- [VMware official free licensing announcement](https://blogs.vmware.com/cloud-foundation/2024/11/11/vmware-fusion-and-workstation-are-now-free-for-all-users/)
- [Broadcom Support Portal](https://support.broadcom.com/)
