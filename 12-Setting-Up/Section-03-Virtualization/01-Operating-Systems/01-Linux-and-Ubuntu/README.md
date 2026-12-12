# Linux and Ubuntu — from kernel to usable virtual machine

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## What Linux is
Linux is a kernel: privileged code mediating memory, processes, storage and devices. A distribution combines it with user-space tools, libraries, package repositories, an installer and support policies. Ubuntu is one such distribution; Kali is another. Linux is not synonymous with Ubuntu, and Bash is a shell rather than the OS. The GNU tools commonly supplied with Linux provide commands such as ls and cat.

## How it works
Application → system call → Linux kernel → driver → virtual or physical hardware. The scheduler shares CPU time; virtual memory maps process addresses to physical pages; filesystems organize persistent bytes; networking exposes sockets and interfaces. User IDs and permissions regulate access. A package manager installs reviewed software and tracks dependencies. Ubuntu LTS releases prioritize a predictable support lifecycle. Desktop includes a graphical environment; Server normally emphasizes command-line administration. WSL2 uses a Linux kernel in a managed utility VM and is not the same as a separately installed Ubuntu VM.

## Installation — standalone guest on Windows
1. Check that the existing hypervisor supports the host CPU and that free RAM and disk are sufficient. Do not disable WSL, VBS or security features. If VirtualBox is not installed, consult its dedicated chapter.
2. Download an amd64 Ubuntu LTS ISO from the official Ubuntu site for an x86-64 host. An existing Ubuntu 24.04 LTS environment need not be replaced merely to follow a new guide.
3. Compare SHA-256 using a trusted official checksum. On Windows: 
```powershell
Get-FileHash -LiteralPath "C:\path\to\ubuntu.iso" -Algorithm SHA256
```

Replace the example path with the actual downloaded file. Hash output is a digest; compare the exact expected value from the vendor.
4. Create a new Linux/Ubuntu VM, for example 2 vCPU, 4 GiB RAM and 30 GiB dynamic disk if resources permit; these are illustrative starting allocations, not official minimums. Attach ISO. Use NAT only for approved outbound updates, or disconnected/internal network for isolated exercises. Do not use physical disk passthrough.
5. Boot installer, select language, keyboard, installation type and user. Select only the dedicated virtual disk; an erase-disk option destroys data on the selected disk. Set unique credentials. Finish installation, reboot, detach media.
6. Verify in the guest. Optionally install supported Guest Additions if needed. Update after verifying network and source; save a clean snapshot if supported. Do not share clipboard or host folders with untrusted guests.

## First administration exercise
```bash
cat /etc/os-release
uname -r
whoami
pwd
ls -la
free -h
df -h .
ip -br addr
apt-cache policy python3
```

- cat reads distribution metadata; uname -r prints kernel release, not distro version.
- whoami gives current identity; pwd shows current path; ls -la lists all entries and attributes.
- free -h reports memory, df -h . reports capacity for the filesystem containing the current directory.
- ip -br addr summarizes interface addresses, which are not public IP proof.
- apt-cache policy shows package candidate/version/origin; does not install.
Expected shape: Ubuntu release fields, kernel string, current user/path, memory/storage table and interface list. Values depend on actual machine.

Create a harmless file in a unique directory:
```bash
root=$(mktemp -d) || exit 1
printf '%s\n' 'Linux training ready' > "$root/note.txt"
cat "$root/note.txt"
ls -la "$root"
```

mktemp creates a new directory; printf writes a newline-delimited string; quotes prevent path splitting; > writes a new file. Expected text Linux training ready. Inspect the inventory; if only note.txt exists, remove that exact file and empty directory with rm -- "$root/note.txt" and rmdir -- "$root". Do not delete unrelated files.

## Updates, services and troubleshooting
sudo apt update refreshes package lists; it does not upgrade installed packages. apt list --upgradable shows available changes. sudo apt upgrade changes installed packages; review before consenting. systemctl status is useful on systemd systems, but not every WSL setup exposes systemd. If boot fails check ISO, architecture and virtual firmware; if DNS fails check intended network and resolver; if apt reports permission errors, use approved admin rights rather than weakening permissions. Avoid adding unknown repositories.

## Self-check
Linux kernel vs Ubuntu distribution? Kernel is core; distro includes the complete OS. Does a guest need a Linux host? No, compatible hypervisor supports guests independent of host OS. Does sudo always mean root access is permitted? No, policy controls privileges.

## Official references
- [Ubuntu Desktop installer](https://ubuntu.com/tutorials/install-ubuntu-desktop)
- [Ubuntu VirtualBox tutorial](https://ubuntu.com/tutorials/how-to-run-ubuntu-desktop-on-a-virtual-machine-using-virtualbox)
- [Ubuntu Server documentation](https://ubuntu.com/server/docs/)
- [WSL architecture](https://learn.microsoft.com/en-us/windows/wsl/wsl2-about)
