# Proxmox Virtual Environment (VE) — server virtualization management

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. All procedures and expected outputs are unexecuted examples for authorized disposable environments. No purchase or change to the learner's computer is required.

## Meaning and architecture
Proxmox VE is a Debian-based virtualization platform with a web management interface. A datacenter is the top-level administrative grouping, a node is a participating host, storage holds disks/ISOs/backups and a VM or container is a managed workload. KVM provides full VM virtualization, QEMU models devices, and LXC supplies system containers. Proxmox also manages logical networks, bridges, storage, access control and optional clustering. A single node is not a high-availability cluster.

## Installation — dedicated or nested lab
The HTB source uses a Proxmox VE ISO in VirtualBox, with 4 GB RAM and 2 vCPU. This is an example, not a production sizing rule. Use only a disposable outer VM with working nested support; check hardware requirements and leave host headroom.
1. Download VE ISO, not PBS or PMG, from official downloads and verify trusted checksum.
2. Create a new VM with compatible Linux architecture, 2 vCPU and 4 GiB if available, a dedicated virtual disk (illustrative 32 GiB), and attach ISO. No physical disk passthrough.
3. With VM off, verify the supported nested VT-x/AMD-V option. If it is unavailable, do not change Windows security or pretend KVM will work.
4. Select private management network (host-only where supported). NAT alone may not allow host-to-guest inbound dashboard access. Do not expose management publicly.
5. Boot graphical installer, read license and disk-selection screen. Proxmox partitions the selected disk. Select only the disposable virtual disk. Configure location/time, unique password and management networking according to approved isolated plan.
6. Reboot and remove ISO. Console shows assigned management URL, normally HTTPS port 8006. Verify server certificate identity via approved method. Authenticate with configured local root account and PAM realm where applicable. Never store actual credentials or URLs in public notes.
7. Inspect Datacenter → node → storage → summary. Verify resources and permissions before creating any workload. Avoid cluster or storage changes just to explore interface.

## Working example (already installed only)
```bash
pveversion
pvesm status
qm list
pct list
free -h
```

pveversion reports version, pvesm status reports configured storage, qm list shows VMs, pct list shows containers, free -h shows guest/host memory for this Proxmox node. A new node may show empty workloads. Expected storage names/status/capacity depend on install. These are read-only inventory commands; don't publish sensitive details.

## First guest exercise
If nested KVM is verified and enough RAM remains within outer allocation, upload an approved small Linux ISO to appropriate ISO-capable storage, Create VM, select new disk and private network, set vCPU/RAM within budget, review summary, install guest only to its own virtual disk, then verify and shut down. For LXC use an official compatible template, not ISO; see LXC chapter. Inner guests are not separate entries in VirtualBox.

## Troubleshooting
Dashboard unavailable: verify displayed address and intended private route. Certificate warning: verify identity, don't blanket bypass. KVM unavailable: check exposed extensions and outer platform support; stop if unsupported. Storage absent: inspect capabilities, do not initialize unknown disks. Always shut down inner workloads before outer guest. Snapshot is not independent backup.

## Official references
- [Proxmox VE overview](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [Requirements](https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements)
- [Downloads](https://proxmox.com/en/downloads/)
- [VE administration guide](https://pve.proxmox.com/pve-docs/pve-admin-guide.html)
