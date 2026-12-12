# Type 3 of 5 — Storage virtualization

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## Definition
Storage virtualization presents logical storage independently of physical devices. The abstraction can operate at block, file or object levels. A logical volume may combine or carve capacity from disks; a virtual disk file presents blocks to a VM. Examples include LVM, storage arrays and software-defined storage. It differs from data virtualization, which presents a logical data/query view rather than storage blocks.

## Mechanism
Physical drives → storage pool/volume group → logical volume → filesystem → application. A mapping layer translates logical block locations to backing devices. With thin provisioning physical blocks are allocated as used, so advertised capacity may exceed available capacity and must be monitored. Snapshots can use copy-on-write, tracking changes instead of full independent copies. RAID/pooling is not a backup; failures and ransomware can affect shared storage.

## Setup
Ubuntu supports LVM installation on a dedicated disk. For a new disposable guest choose LVM in the installer only after verifying the virtual disk. Never initialize a physical disk for this optional chapter. Existing LVM tools can inspect physical volumes, volume groups and logical volumes; installation and resizing need approved administrator access. VirtualBox dynamic VDI is a second concrete example: create a new guest disk via UI, choose dynamic allocation, assign logical maximum and monitor host free space.

## Practical read-only lab
```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
df -h .
command -v pvs
command -v vgs
command -v lvs
```

lsblk shows device hierarchy; -o selects columns; df shows filesystem capacity, not virtual disk file bytes; command -v checks installed utilities. On an already configured LVM guest with permission, pvs, vgs, lvs display metadata; absence of volume groups is normal on a non-LVM system. Do not run pvcreate, mkfs or repartition disks. Compare block device size vs filesystem size; note differences due to partitioning, filesystem overhead and reserved blocks.

Optional conceptual example: two 100 GiB disks form a 200 GiB raw pool before overhead/redundancy; allocate two logical volumes 60 and 80 GiB, leaving 60 GiB raw in this simplified nonredundant illustration. Real usable capacity depends on metadata, RAID and policy.

## Troubleshooting
Guest reports free space but host disk full: dynamic backing storage or snapshots exhausted host. Logical volume larger than filesystem: resize operations are separate and filesystem-specific. Missing LVM: no need to install to view ordinary disks. Use independent backups and restore tests.

## Review
Does thin provisioning create free physical capacity? No. Is storage virtualization a SQL view? No. Is a snapshot a complete independent backup? No.

## Official references
- [Ubuntu LVM concepts](https://ubuntu.com/server/docs/about-logical-volume-management-lvm/)
- [Ubuntu LVM management](https://ubuntu.com/server/docs/how-to/storage/manage-logical-volumes/)
- [Oracle VirtualBox VM storage settings](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
