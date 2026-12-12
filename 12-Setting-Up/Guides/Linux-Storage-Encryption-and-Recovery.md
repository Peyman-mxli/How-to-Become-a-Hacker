# Linux storage, LVM, LUKS and recovery

[Section 4](../04-Linux.md)

## Layers and purpose
PV = physical volume initialized for LVM; VG = pool of PV capacity; LV = logical block device; filesystem organizes files. Ordinary LVM provides flexible allocation but not encryption/redundancy. Resizing LV and filesystem are distinct operations. RAID can add redundancy when explicitly configured, not backup.
LUKS = Linux Unified Key Setup; stores encryption metadata and keyslots. cryptsetup manages mappings; dm-crypt encrypts blocks in kernel. A typical order is disk → partition → LUKS → PV → VG → LV → filesystem. Other arrangements exist. Installer encryption checkbox does not guarantee LVM. Unencrypted boot/EFI partitions may exist. A passphrase protects access to a volume key; loss of all keys can cause permanent data loss. An unlocked guest is not protected against processes with access.
Swap holds memory pages; hibernation saves memory for resume; swap without hibernate does not configure suspend-to-disk. Protect sensitive swap and backups too. Storage Spaces and historical CoreStorage are analogous storage abstractions, not identical encryption.

## Optional lab B — inspect existing guest only
```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
findmnt /
swapon --show
command -v cryptsetup
command -v lvs
```

lsblk reports device hierarchy; crypto_LUKS signature and crypt mapper can indicate encryption; findmnt shows root source; swapon reports active swap; command -v checks availability. Actual layout varies. On an already configured authorized LVM guest, sudo pvs, sudo vgs, sudo lvs display metadata. For exact existing mapping, sudo cryptsetup status MAPPING_NAME displays state; substitute actual name only. No formatting, repartitioning, resizing or key changes. A status output does not establish recoverability.

## Optional lab C — clean snapshot and restore
Use only a disposable already-installed VM. Verify guest work, gracefully shut down, confirm powered off. Manager → Snapshots → Take → Initial Setup; include date, OS and completed tasks. Boot, create a harmless test file, shut down, preserve any necessary work, restore snapshot, boot and verify file absent. Restoration discards later state; never do on valuable guest. Snapshot uses dependent backing disks, not independent backup. A full clone and linked clone have different dependencies. Never manually delete differencing files; inspect host storage.

## Host-layer encryption
Disk-image encryption protects stored disk blocks; Oracle documents distinct configuration, saved-state and EFI encryption. Do not equate disk encryption with complete VM coverage. Guest LUKS does not automatically protect host logs or VM configuration; running memory can contain plaintext. Review version, Extension Pack license and exact clone/export/backup limitations. For optional disposable setup: power off, create recoverable backup, verify licensed feature, select needed encryption scope, store unique passphrase securely, verify boot and restore. No encrypted clone guarantee; do not weaken security or expose passwords in terminal. No actual encryption or snapshot was performed.

## Review
LVM vs LUKS? Allocation vs encryption. Snapshot vs backup? Dependent restore point vs independently recoverable copy. Does RAID replace backup? No. Does encryption protect all runtime memory? No. Is a boot password equivalent to Linux login? No. Why verify recovery? Loss of keys or backing storage can prevent access.

## Official references — reviewed December 12, 2026
- [Parrot 7.5 release notes](https://parrotsec.org/blog/2026-12-05-parrot-7.5-release-notes/)
- [Downloads and current requirements](https://www.parrotsec.org/download/?edition=special)
- [Parrot VirtualBox guide](https://parrotsec.org/docs/virtualization/install-parrot-on-virtualbox/)
- [Installation](https://www.parrotsec.org/docs/installation/installation-parrot/)
- [Package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
- [Debian apt](https://manpages.debian.org/trixie/apt/apt.8.en.html), [apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html), [dpkg](https://manpages.debian.org/unstable/dpkg/dpkg.1.en.html)
- [Ubuntu LVM](https://ubuntu.com/server/docs/explanation/storage/about-lvm/), [Linux dm-crypt](https://docs.kernel.org/admin-guide/device-mapper/dm-crypt.html), [cryptsetup FAQ](https://github.com/mbroz/cryptsetup/blob/main/FAQ.md)
- [VirtualBox 7.2 VM management](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html), [storage](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/storage.html), [security](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Security.html), [advanced topics](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/AdvancedTopics.html), [Extension Pack](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/configuring-virtualbox.html)
- [Git clone](https://git-scm.com/docs/git-clone)
- [Python 2 sunset](https://www.python.org/doc/sunset-python-2/)
- [NetExec history](https://github.com/Pennyw0rth/NetExec/blob/main/README.md)
- [BlackArch](https://www.blackarch.org/), [BackBox](https://backbox.dev/en/backbox-linux.html)
