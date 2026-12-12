# Virtual disk and image formats — VDI, VMDK, VHD, VHDX, ISO, OVF and OVA

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## Formats explained one by one
| Format | Meaning | Function |
|---|---|---|
| VDI | Virtual Disk Image | Native VirtualBox virtual disk |
| VMDK | Virtual Machine Disk | Common VMware virtual disk; multiple extent types possible |
| VHD | Virtual Hard Disk | Older virtual hard disk format |
| VHDX | Virtual Hard Disk v2 | Modern Hyper-V disk format; not assume every hypervisor supports it |
| ISO | Optical disc image | Installation media, normally read-only in guest |
| OVF | Open Virtualization Format | Appliance description and related disk files |
| OVA | Packaged OVF appliance | Single archive containing appliance components |

A disk stores blocks, not automatically full VM settings. Firmware, controllers, snapshots and guest drivers matter. A dynamic disk grows toward logical maximum; fixed disk preallocates. Thin allocation does not create extra physical storage. Snapshot differencing files depend on parents; copying only a base disk can omit recent data.

## Setup and use
Create new virtual disk through hypervisor manager when defining a VM. Select supported format, dynamic/fixed, size and dedicated directory. Attach verified ISO to optical drive, not hard disk. For appliances use supported import workflow, inspect config and licenses before boot. Do not trust images from unknown sources.

## Optional conversion example
Only for powered-off disposable standalone disk, independent backup, no dependent snapshots, sufficient storage and absent destination:
```bash
VBoxManage clonemedium disk "training.vdi" "training-copy.vmdk" --format VMDK
```

clonemedium copies a medium; disk selects media type; source/destination are paths; format selects target format. Verify installed-version syntax and use showmediuminfo for metadata. Do not overwrite. Expected new disk with matching intended logical capacity, not identical bytes or guaranteed bootability. A converted disk is not a complete VM export.

## Verify a downloaded ISO
```powershell
Get-FileHash -LiteralPath "C:\path\to\training.iso" -Algorithm SHA256
```

Compare with trusted vendor checksum; hash calculation alone is not authenticity proof. If mismatch, don't boot. On Linux sha256sum filename serves similar purpose.

## Troubleshooting
No boot: ISO vs disk attachment, firmware and boot order. Space problem: dynamic backing file/snapshots can grow even if guest reports free space. Conversion failure: inspect format support, disk state and snapshot chain; retain original. Never perform destructive disk operations against host.

## References
- [VirtualBox working with VMs](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
- [VBoxManage commands](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html)
- [Hyper-V overview](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview)
