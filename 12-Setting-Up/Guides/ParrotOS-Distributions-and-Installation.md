# ParrotOS and security distributions — installation guide

[Section 4](../04-Linux.md) · [Virtualization library](../Section-03-Virtualization/README.md)

## Distributions individually
- Parrot Security: Debian-derived security tooling; Home differs in preinstalled packages. [Official downloads](https://www.parrotsec.org/download/).
- Kali: Debian-derived rolling security distribution, installer and prebuilt VMs. [Complete Kali chapter](../Section-03-Virtualization/01-Operating-Systems/02-Kali-Linux/README.md).
- BlackArch: Arch-based tool distribution/repository, uses pacman. [Official media](https://blackarch.org/downloads.html). Do not run Arch bootstrap on Ubuntu. Existing guest: cat /etc/os-release and pacman -Q inspect state.
- BackBox: Ubuntu-derived security desktop; APT/dpkg. [Project](https://linux.backbox.org/). Verify its own release requirements; do not assume the latest Ubuntu release is its base. Existing guest: cat /etc/os-release, apt-cache policy git.

Do not install all four; choose supported environment. HTB walkthrough uses Parrot; full procedure below applies to Parrot only.

## Optional lab A — prepare and install a disposable Parrot VM
1. Confirm owned compatible host, free RAM and disk and approved connectivity. Previous VirtualBox-on-WSL purge is not fully verified, and no new hypervisor install is needed. Consult earlier host readiness chapter first.
2. Select Security edition, Live ISO, AMD64 for x86-64. Current requirements 4 GB RAM, 8 GB recommended, 40 GB disk. Example starting configuration if host supports it: 2 vCPU, 4 GiB RAM and 50 GiB dynamic disk; not performance guarantee. Use current requirements rather than historical 20 GB.
3. Download official media and compare hash to trusted vendor reference. Windows:
```powershell
Get-FileHash -LiteralPath "C:\path\to\parrot.iso" -Algorithm SHA256
```

Use actual path. Hash alone is not authenticity proof.
4. Create VM named Parrot-Training, type Linux/Debian 64-bit, dedicated folder/disk and ISO attached as optical media. No physical host disk; private or disconnected network initially, approved NAT for updates; no unnecessary clipboard or shared folders.
5. Boot GRUB, Try/Install. GRUB selects boot path; live desktop is temporary by default. Right Ctrl commonly releases mouse, check actual hotkey.
6. Launch graphical installer, choose language, location, keyboard and account. Inspect selected guest disk and summary. Erase disk is destructive to selected target; stop if any unrelated disk appears. Select encryption and swap without hibernate where offered; confirm real LUKS/LVM layout. Choose distinct strong user password and disk passphrase; store securely.
7. Install, reboot, detach ISO if needed, unlock encrypted volume then log in. Inspect system; update using approved package workflow. Shut down normally for snapshot. Do not accept optional separate licenses without need.

## Read-only verification
```bash
cat /etc/os-release
uname -m
uname -r
whoami
hostname
free -h
lsblk -o NAME,TYPE,SIZE,FSTYPE,MOUNTPOINTS
findmnt /
swapon --show
```

cat displays distro metadata; uname -m architecture, -r kernel; whoami identity, hostname machine; free -h memory; lsblk selected block fields; findmnt root mount; swapon swap. Expected Parrot release and actual intended storage layout; values vary. Check encryption separately rather than relying solely on boot prompt. Keep raw identifiers private.

| Symptom | Remedy |
|---|---|
| Wrong guest detected | Select Debian type manually |
| Mouse captured | Check configured host key |
| Low memory | Measure host reserve, reduce concurrent workload |
| Live starts again | Review boot order and ISO attachment |
| Unexpected disk | Stop before partitioning |
| Unlock fails | Check keyboard and securely stored passphrase |
| No networking | Verify approved adapter, route and DNS |
| Hypervisor unsupported | Defer; preserve Windows security |

Review: AMD64 is not AMD-only; GRUB is bootloader; Live is not necessarily incapable of writing disks; host disk must remain untouched. No exercise executed.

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
