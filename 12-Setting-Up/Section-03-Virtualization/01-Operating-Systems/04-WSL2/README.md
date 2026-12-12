# WSL 2 — Linux on Windows without a conventional desktop VM

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## Meaning and mechanism
WSL is Windows Subsystem for Linux. WSL 1 translated Linux system calls; WSL 2 uses a real Linux kernel in a lightweight managed VM. Windows manages the VM lifecycle and integrates paths, networking and commands. Multiple distributions can share infrastructure; it is not equivalent to an isolated bare-metal Linux host. A distro can see mounted Windows drives; do not treat it as a sandbox for unknown executables. Docker Desktop may use WSL 2 as backend.

## Installation or existing setup
On supported Windows, Microsoft documents wsl --install for a new installation, potentially requiring elevation and restart. For an existing setup, do not reinstall. From Windows PowerShell:
```powershell
wsl --status
wsl --list --verbose
wsl --list --online
```

Status summarizes WSL configuration; verbose list shows installed distributions and WSL version; online list requires internet and shows install candidates. If a new distro is needed and approved, use wsl --install -d with the exact name in online list; no need to add Kali if existing Ubuntu suffices. WSL distro removal using --unregister permanently deletes its data; do not run it here.

## Working example
```powershell
wsl -d Ubuntu -- uname -r
```

Replace Ubuntu with actual registered name. -d selects distribution; -- separates options from Linux command; uname -r reports kernel. In Linux:
```bash
pwd
cat /etc/os-release
df -h .
ip -br addr
```

Expected local OS and filesystem information. Keep Linux workloads in Linux filesystem where performance matters; Windows drive mounts are a different filesystem boundary. Use \\wsl.localhost from Windows for supported file access.

## VirtualBox package dialog
The native Ubuntu apt installation in the lesson is intended for a Linux host. Installing virtualbox-ext-pack in WSL does not install Windows VirtualBox. If a debconf license screen is open, Tab/Enter advances; decline optional pack if not needed or terms not accepted. Wait for package manager to finish; inspect state with dpkg -l virtualbox virtualbox-ext-pack and dpkg --audit. Do not force-remove dependencies or kill the package manager. No claim is made that current package state is known. A Windows host installation is a separate operation. VirtualBox and WSL/Hyper-V can coexist in some supported configurations but performance and nested support vary. Preserve Windows security settings.

## Review
WSL2 is virtualized Linux, not an independent arbitrary guest manager. WSL --shutdown stops all WSL distributions and may interrupt Docker; do not use it as routine diagnosis.

## Official references
- [WSL install](https://learn.microsoft.com/windows/wsl/install)
- [WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
- [WSL compatibility FAQ](https://learn.microsoft.com/en-us/windows/wsl/faq)
- [Docker WSL backend](https://docs.docker.com/desktop/features/wsl/)
