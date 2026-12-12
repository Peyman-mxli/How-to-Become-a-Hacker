# 04 — Linux

Module 12 | Section 4/22 | December 12, 2026

[Module index](README.md) · [Parrot and distributions](Guides/ParrotOS-Distributions-and-Installation.md) · [Storage and encryption](Guides/Linux-Storage-Encryption-and-Recovery.md) · [APT and Git](Guides/APT-Git-and-Reproducible-Linux-Setup.md) · [All 29 tools explained](Tools/04-Linux-Security-Tool-Catalog.md) · [Command reference](Tools/04-Linux-Setup-Commands.md) · [Visual atlas](Assets/04-Linux.svg) · [Offline learning](Assets/04-Linux-Interactive.html)

## Expanded individual tool training

[Open all 29 individual chapters](Section-04-Linux-Tools/README.md). Each topic has its own directory, installation/verification guidance, mechanism, example, troubleshooting and official references. Shared synthetic lab fixtures and category index are included.

## Learning objectives
Select an appropriate Linux distribution, plan a dedicated Parrot Security guest, distinguish storage allocation from encryption, manage packages and downloaded source, and design rollback/recovery. All examples are illustrative, for owned disposable training environments. No actual installation or graded lab required in supplied text.

## Distributions
Linux is the kernel; a distribution includes user-space tools, repositories, package manager and maintenance policies. The source names ParrotOS, Kali Linux, BlackArch and BackBox. Pwnbox is HTB's hosted workspace, not a separate distribution. Choose a distro by requirements, documentation, compatibility and resources, not the largest tool count.

| Distribution | Base | Package manager | Focus |
|---|---|---|---|
| Parrot | Debian | APT/dpkg | Security and general use |
| Kali | Debian | APT/dpkg | Security assessment |
| BlackArch | Arch | pacman | Arch-based security tooling |
| BackBox | Ubuntu | APT/dpkg | Curated security tools |

The text says three editions but enumerates Security and Home only. Live, Virtual and IoT are delivery categories. Current Parrot 7.5 release notes are dated December 5, 2026; source screenshots include Parrot 6.3. The current Security download page lists 4 GB RAM (8 GB recommended) and 40 GB storage. Do not rely on the source's older >20 GB suggestion.

## VM setup and installation
Choose official Security Live ISO for AMD64 (x86-64, including compatible Intel processors), verify published checksum and provenance, create disposable VM in supported host hypervisor, specify Debian type if not automatically recognized, name/location, RAM/vCPU, dedicated virtual disk. Select GRUB Try/Install to enter live desktop; live mode is not a permanent installation unless storage is explicitly changed or persistence configured. Right Ctrl commonly releases VirtualBox input on Windows/Linux; check configured host key. Launch installer (Calamares in source; labels vary), choose locale, keyboard, account and disk. Erase-disk destroys selected disk; verify it is ONLY the disposable virtual disk. Choose encrypt system and swap without hibernate as applicable; inspect actual storage layout rather than assuming LVM. Reboot, detach ISO if needed, unlock encryption passphrase, then sign in with account password.

Learner previously requested removing VirtualBox from WSL after extension-pack installation failed. Purge returned to prompt with missing-vboxusers warning. Complete removal and package consistency remain unverified. Do not reinstall VirtualBox or create a VM for this lesson; preserve WSL/Docker.

## LVM and LUKS
Logical Volume Manager pools physical volumes (PV) into volume groups (VG) and allocates logical volumes (LV). Filesystems live above block devices; LVM alone neither encrypts nor supplies redundancy. Specific RAID configurations can provide redundancy, not a backup. LUKS (Linux Unified Key Setup) supplies encryption metadata/keyslots and works with dm-crypt and cryptsetup. A typical encrypted LVM stack is disk → partition → LUKS → PV/VG/LV → filesystem, but actual order varies. Installer checkbox does not guarantee LVM. Swap backs memory pages; hibernation stores system state. Swap without hibernate does not configure suspend-to-disk. Encryption coverage of boot/swap/backups matters. Strong unique passphrases and secure recovery are essential. Encryption at rest does not protect an unlocked system from authorized running processes or malware. Source analogies Windows Storage Spaces and historical macOS CoreStorage are not equivalent to LUKS.

## APT and repositories
APT (Advanced Package Tool) resolves dependencies, package selection and repository metadata; dpkg manages .deb package state locally. Sources under /etc/apt/sources.list and /etc/apt/sources.list.d/ (including .sources) define trusted repositories. Source prose path typo corrected; command:
```bash
cat /etc/apt/sources.list.d/parrot.list | grep -v "#"
```

cat reads file; pipe transfers text; grep -v excludes every line containing # (not just full-line comments). Current Parrot 7 documentation uses echo; source examples use historical lory/rolling. Never paste Parrot repos into Ubuntu.

Source update chain (not executed):
```bash
sudo apt update -y && sudo apt full-upgrade -y && sudo apt autoremove -y && sudo apt autoclean -y
```

update refreshes indexes; full-upgrade can remove/install packages; autoremove removes auto-installed packages no longer needed; autoclean removes obsolete package-cache files; -y assumes yes for ordinary prompts; && proceeds only after zero exit status. Earlier steps are not rolled back on failure. Prefer reviewing simulated changes; official Parrot recommends parrot-upgrade for whole-system updates. No automatic cleanup on learner's existing WSL.

## Tool inventory and GitHub
Source lists 29 entries, individually explained in catalog. A tool's name may differ from its package and binary. Python 2 reached EOL January 2020; prefer Python 3. NetExec is maintained successor to CrackMapExec. Source bulk installation expands cat tools.list | tr newline-to-space via command substitution; unquoted output splits words and can expand globs. Avoid blindly executing arbitrary lists or installing every tool. Use reviewed names and simulate. Source Git clone example uses PEASS-ng (Linux/Windows privilege-assessment scripts); cloning downloads code, not execution. Inspect provenance, license, revision and content. Supplemental Git lab uses benign documentation. ls -l displays file type, mode, link count, owner/group, size, timestamp and name.

## Snapshots and VM encryption
Shut down normally before clean baseline snapshot named Initial Setup; document verified updates and packages. VirtualBox snapshots normally use disk differencing chains, optionally capturing runtime state. Restore reverts later changes; preserve needed files first. Snapshot is not independent backup, and manually deleting differencing files can break recovery. Disk-image encryption is distinct from broader VM configuration/saved-state encryption. Oracle documents separately licensed Extension Pack for disk-image encryption; inspect release-specific scope, clone restrictions and recovery procedures. Do not assume memory, logs, exports or all snapshots are encrypted. Keep independent protected backups and recovery keys. No encryption or license acceptance performed.

## Status
No graded questions or mandatory practical in supplied section. +10 displayed, not verified earned. Optional practice only in GitHub. No commands, downloads, installations, updates, snapshots or encryption changes performed for Section 4. Next actual Section 5/22.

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
