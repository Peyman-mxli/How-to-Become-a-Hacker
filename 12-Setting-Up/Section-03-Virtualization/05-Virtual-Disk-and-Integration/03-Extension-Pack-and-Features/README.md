# VirtualBox Extension Pack — licensing, features and installation

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## What it is
Host-side optional .vbox-extpack package, distinct from guest-side drivers. The base package alone can create ordinary VMs. Oracle separately licenses the pack; review license before accepting. Do not assume workplace use is covered by personal/educational terms.

## Source-listed features, one at a time
| Feature | What it means | Practical relevance |
|---|---|---|
| USB 2.0/3.0 | Virtual USB controllers and possible physical USB passthrough | Devices may be made available to guest; exact base/pack requirement depends on release |
| VirtualBox RDP / VRDP | Host-side remote display protocol for guest console | Remote admin surface; not necessary for local VM use |
| Disk encryption | Protect virtual disk contents at rest with supported encryption | Key/recovery management; not substitute for guest access control |
| PXE boot | Network boot via Preboot Execution Environment | VM can load boot resources from authorized network; adapter/firmware version matters |
| NVMe | Non-Volatile Memory Express controller interface | Virtual storage controller; newer base releases include NVMe emulation |

Oracle 7.2 documents VRDP, AES disk-image encryption and cloud integration among pack features. The HTB list reflects older/version-dependent behavior; NVMe moved to the base package in 7.2. Do not install pack to obtain capabilities already present.

## Installation when needed
On Windows download matching version from official VirtualBox Downloads. Open VirtualBox extension manager, choose verified .vbox-extpack, read separate license, accept only if eligible and needed; administrative approval may be required. Version mismatch can fail. No remote console, USB passthrough or encryption change is necessary for the introductory lab.
On native Ubuntu the source apt command includes virtualbox-ext-pack and may show a debconf license screen. Tab/Enter advances; decline if not needed or terms not accepted. WSL does not become a Windows VirtualBox host by installing Ubuntu packages. Wait for package manager to finish; inspect dpkg --audit if interrupted. No actual current package state inferred.

## Verify
```bash
VBoxManage --version
VBoxManage list extpacks
```

Version reports host program; list extpacks reports registered packs and versions. Empty/zero packs is normal for base install. A pack showing unusable may indicate mismatch; follow vendor documentation. On native Ubuntu package metadata is not the same as registered extension state.

## Troubleshooting and review
License not accepted: do not bypass; use base. Wrong version: choose matching package or defer. Need USB: check current base capabilities and user permissions first. Keep VRDP off unless explicitly needed and privately protected. Encryption without recovery key can cause data loss. PXE is not an ISO; NVMe is a device interface, not a disk-image format.

## References
- [Oracle extension pack configuration](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/configuring-virtualbox.html)
- [Oracle release notes](https://docs.oracle.com/en/virtualization/virtualbox/7.2/relnotes/ChangeLog.html)
- [VirtualBox downloads](https://www.virtualbox.org/wiki/Downloads)
- [VBoxManage](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html)
