# VirtualBox, Virtual Disks and Guest Lifecycle

[Section 3](../03-Virtualization.md)

## Prerequisites and boundaries

Use an owned computer, free base package if installed, official supported guest media, adequate storage and existing virtualization support. No paid extension required for a basic guest. Do not install VirtualBox inside WSL merely because the source shows an Ubuntu command. A normal Linux host and a WSL distribution have different kernel/device constraints. All examples below are optional and unexecuted.

## Understand virtual hardware

vCPU schedules guest execution on host CPU; RAM backs guest memory; virtual disk stores guest blocks in an image file; virtual NIC provides logical networking. The guest OS controls its virtual devices. Host scheduler, storage and hypervisor remain shared. A resource can appear dedicated to the guest while still contending physically.

Disk formats: VDI is native to VirtualBox, VMDK common in VMware, VHD from the virtual hard disk family. ISO is bootable/readable optical media. Fixed and dynamic allocation affect initial file size and growth, not guest maximum capacity. A disk is only one part of a VM: firmware (BIOS/UEFI), controller type, CPU architecture, MAC address, configuration and snapshots matter.

## Optional lab A — Inspect readiness without changes

Windows PowerShell:
```powershell
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors,VirtualizationFirmwareEnabled,SecondLevelAddressTranslationExtensions
Get-CimInstance Win32_ComputerSystem | Select-Object HypervisorPresent,TotalPhysicalMemory
Get-PSDrive -PSProvider FileSystem | Select-Object Name,Free
wsl.exe --list --verbose
Get-Command VBoxManage -ErrorAction SilentlyContinue
```

Get-CimInstance queries CIM data; Win32_Processor and Win32_ComputerSystem are classes; Select-Object projects fields. VirtualizationFirmwareEnabled and SLAT fields describe exposed capabilities, which may be masked when a hypervisor is active. HypervisorPresent indicates Windows sees one, not whether nested virtualization works. Free is bytes. WSL list verbose reports distro status and WSL version. Get-Command checks the executable search path; absence does not prove VirtualBox is uninstalled, since its directory may not be in PATH. If installed, use the approved executable path. Expected output shape: hardware fields, storage and optional command path; values depend on host. No BIOS or Windows settings change.

On native Ubuntu only, check packages before any optional installation:
```bash
apt-cache policy virtualbox virtualbox-ext-pack
command -v VBoxManage
```

apt-cache policy reports package candidates and repositories without installing; command -v resolves command availability. No candidate is a finding, not permission to add arbitrary repos. The source's sudo apt install ... -y is an installation command, requires admin privileges and may involve licensing prompts. Review release compatibility and terms first.

## Optional lab B — Create one benign guest (only if compatible)

1. Download an official supported Linux ISO from its vendor; compare a locally computed SHA-256 against a trusted published checksum. A hash alone is not proof of authenticity.
2. If VirtualBox already runs correctly, create a VM named Training-Guest in a dedicated folder, using the correct Linux type and architecture. Illustrative allocation: 2 vCPU, 2 GiB RAM and 20 GiB dynamically allocated disk for a lightweight guest; check actual distro requirements and available host headroom.
3. Attach the ISO to virtual optical storage. Select NAT for approved outbound access only if needed, or disconnect the network for an offline exercise. No bridged adapter, port forwarding or shared folders are needed.
4. Review storage: the guest should see only its dedicated virtual disk. Boot ISO and follow guest installation; never select physical host disks or raw-disk passthrough.
5. Reboot and detach installer ISO if necessary. Verify guest OS, memory and disk from within the guest. Shut down normally.
6. Optionally create a snapshot after clean setup; record its name/time. A snapshot depends on the VM storage chain, not an independent backup.

If supported guest integrations are needed, use Guest Additions matching the host release and review shared clipboard/drag-drop/folders. These are not the Extension Pack. Do not install optional separately licensed features by default.

## VBoxManage inspection and disk conversion

Only if installed, use:
```bash
VBoxManage --version
VBoxManage list vms
VBoxManage list runningvms
VBoxManage list extpacks
VBoxManage showvminfo "Training-Guest"
```

Version identifies CLI; list vms inventories registered VMs; runningvms filters active ones; extpacks lists host extension packs; showvminfo selects a named VM. Results may reveal private paths; keep raw output private. If the named guest is absent, stop; do not assume example names exist.

Optional conversion demonstration using a powered-off disposable standalone disk with no dependent snapshots, verified free space and a new destination:
```bash
VBoxManage clonemedium disk "training-source.vdi" "training-copy.vmdk" --format VMDK
```

clonemedium creates a copy; disk identifies medium type; source and destination specify exact paths; format selects target type. Verify installed-version syntax with VBoxManage help clonemedium, source/destination before execution, and inspect the resulting medium with showmediuminfo. Do not use --existing or overwrite a valuable disk. Compare expected logical capacity and boot compatibility using a disposable VM; different formats produce different bytes, so identical file hashes are not expected. Keep the original. A disk clone is not a full VM export.

## Troubleshooting and cleanup

| Symptom | Possible reason | Safe action |
|---|---|---|
| VT-x/AMD-V unavailable | Firmware, host hypervisor or platform limits | Read diagnostics; preserve existing security features |
| Guest slow | Contention or alternative Hyper-V backend | Reduce concurrent workloads and check documented support |
| No boot device | Missing ISO, boot order or firmware mismatch | Review VM settings, not physical disks |
| Disk full | Dynamic image grew; snapshots consume storage | Stop workloads and inspect free space |
| No network | Chosen mode or guest config | Check intended mode; avoid unapproved bridged access |
| Clone fails | Missing space, active disk or snapshot dependency | Stop; verify source state and target path |

For a disposable guest, shut down; confirm exact VM name, disk ownership and snapshots; use the manager's remove-only option if preserving files, or delete only the confirmed training VM files if no longer needed. Never remove unrelated VM directories. Record results, not credentials. No actual runtime evidence exists for this guide.

## Review

1. Does 2 vCPU mean two exclusive physical cores? No.
2. Is a VDI an ISO? No; virtual writable disk versus installation medium.
3. Are Guest Additions installed on host? No, inside supported guests.
4. Does copying a disk migrate the whole VM? No, configuration and snapshot dependencies matter.
5. Is a snapshot an independent backup? No.
6. Does VirtualBox base GPLv3 cover Extension Pack terms? No.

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
