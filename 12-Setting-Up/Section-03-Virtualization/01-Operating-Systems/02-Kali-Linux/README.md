# Kali Linux — security-focused Linux distribution

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## What it is and why use it
Kali is a Debian-derived Linux distribution maintained for security training, assessment and forensics. It includes curated security tooling, packaging and configuration; it is not a different kernel architecture and does not grant access to anything. Ubuntu is a general-purpose distribution; Kali favors specialized workflows and a rolling package ecosystem. Learn Linux fundamentals before using tools. Use Kali only in explicitly authorized labs.

## Installation choices
A prebuilt VM is convenient; an installer ISO gives greater control; WSL or containers expose a subset of Linux user-space capabilities and do not reproduce every kernel/device feature of a full VM. On a Windows laptop, prefer one ordinary VM if compatible. Do not dual-boot or replace Windows for this chapter.

### Option A — Official VirtualBox image
1. Visit Get Kali → Virtual Machines → VirtualBox amd64 (for compatible x86-64 host).
2. Download archive and verify vendor SHA-256; for stronger authenticity follow official signature-verification instructions with independently trusted key information. Never use a modified image from an unknown source.
3. Extract the archive with a supported tool such as 7-Zip into a dedicated folder. In VirtualBox use Machine → Add (or open the supplied .vbox configuration); prebuilt images are not necessarily OVA files.
4. Review allocated RAM, vCPU, disk and network before boot. Example 2 vCPU and 3–4 GiB if host permits. Keep shared folders/clipboard disabled unless explicitly needed. NAT for approved updates or disconnected network for offline study.
5. Follow official image login instructions, immediately change any supplied default password inside the guest, and keep it private. Do not expose guest services publicly.
6. Verify OS/version and update from official repos after reviewing available changes.

### Option B — ISO
Download official installer image, verify, create dedicated VM/disk, boot ISO, configure locale/user/partitioning, choose appropriate desktop and package selection, install bootloader on the guest disk, reboot/detach ISO. Never attach a physical disk. Check current installation guide and requirements instead of assuming example sizes suit all selections.

## How to work with Kali — benign first lab
```bash
cat /etc/os-release
uname -m
id
ip -br addr
ip route
command -v python3
command -v curl
apt-cache policy kali-linux-default
```

- uname -m returns CPU architecture; id shows UID/GID/groups; ip route lists routing choices; command -v resolves available executable; apt-cache policy checks package metadata.
- Expected distribution Kali GNU/Linux, an appropriate architecture (often x86_64), current identities, local interfaces and tool paths if present. No scanning or credentials collected.
- Run a harmless local Python example:
```bash
python3 -c 'print("Kali lab ready")'
```

-c executes supplied Python source, print writes fixed text. Expected Kali lab ready.
- sudo apt update refreshes package index; apt list --upgradable previews available changes. Kali's official documentation commonly uses full-upgrade for rolling upgrades; that may remove packages, so review before approval and back up first. Do not blindly mix Ubuntu and Kali repositories.

## Troubleshooting
Missing networking: check VM adapter mode, IP/route and DNS. Slow desktop: reduce concurrent workloads rather than disabling host security. Missing tool: verify official package and necessity; do not install entire tool collections just because available. Untrusted image: discard and download official. If VirtualBox cannot coexist with WSL/Hyper-V on this host, keep existing setup and use an approved alternative.

## Review
Kali is not required for every cybersecurity task; tools still need understanding and permission. A prebuilt VM already includes configured guest tools, but review its settings. A successful terminal command is not proof every security tool works.

## Official references
- [Get Kali](https://www.kali.org/get-kali/)
- [Official image verification](https://www.kali.org/docs/introduction/download-official-kali-linux-images/)
- [Import pre-made VirtualBox VM](https://www.kali.org/docs/virtualization/import-premade-virtualbox/)
- [Kali ISO installation](https://www.kali.org/docs/installation/hard-disk-install/)
- [Kali VirtualBox guest setup](https://www.kali.org/docs/virtualization/install-virtualbox-guest-vm/)
