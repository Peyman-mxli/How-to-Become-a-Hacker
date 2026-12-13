# 05 — Windows

Module 12 | Section 5/22 | December 12, 2026

[Module index](README.md) · [Baseline and updates](Guides/Windows-Baseline-and-Updates.md) · [Package management and automation](Guides/Chocolatey-and-Windows-Automation.md) · [WSL and isolation](Guides/Windows-WSL-and-Lab-Isolation.md) · [Tool catalog](Tools/05-Windows-Tool-Catalog.md) · [Command reference](Tools/05-Windows-Setup-Commands.md) · [Visual atlas](Assets/05-Windows.svg) · [Offline tools](Assets/05-Windows-Interactive.html)

## Objectives and source
Based on the supplied complete HTB Section 5. Learn Windows preparation, updates, PowerShell modules, package management, terminals, WSL and lab recovery. Source commands are illustrative; no mandatory graded exercise.

## Windows platform
Windows is both an assessment target and an administration platform. Active Directory centralizes identities, groups and policy; SMB (Server Message Block) supports network file and resource access. Native Windows tools can make administration easier. This does not grant authorization or justify avoiding monitoring. Building a minimal, reviewed setup improves knowledge of dependencies, reduces unnecessary services and troubleshooting, and supports controlled compatibility testing.

## Installation and licensing
Source Windows 10 example: 1 GHz processor, preferably dual core, 2 GB minimum/4 GB preferred RAM, 60 GB storage/80 GB preferred, one or more adapters. Historical developer VM description lists Windows 10 version 2004, SDK, Visual Studio 2019 with UWP/.NET/Azure workflows, VS Code, Ubuntu WSL, developer mode, example credentials and 90-day trial. These are source claims, not verified current image contents; the archive filename and description differ in vintage. Do not use historical credentials or assume the link remains supported. Windows 10 22H2 ordinary support ended October 14, 2025; LTSC and ESU differ. Prefer supported licensed Windows. Windows 11 generally requires supported 64-bit CPU, two cores, 4 GB RAM, 64 GB storage, TPM 2.0 and UEFI Secure Boot capability; check virtual-machine requirements. Do not bypass licensing or hardware requirements.

## Updates and execution policy
PowerShell modules package commands. Get-ExecutionPolicy -List shows scopes in precedence order: MachinePolicy, UserPolicy, Process, CurrentUser, LocalMachine. Undefined means no configured value at that scope, not necessarily unrestricted. Get-ExecutionPolicy without arguments reports effective policy. Process scope expires with session; execution policy is not a security boundary. The source temporarily uses Unrestricted; we do not relax policy for this lesson.
PSWindowsUpdate is a third-party PowerShell Gallery module by Michal Gajda. Install-Module installs, Import-Module loads code; the source uses Install-WindowsUpdate -AcceptAll and Restart-Computer -Force. These can change software and interrupt work. Review module provenance and updates, prefer standard Windows Update for ordinary maintenance, schedule restart and verify update history. No module installed or update applied.

## Chocolatey
Chocolatey manages Windows packages, dependencies and installer scripts. Community and licensed offerings differ. The source's old bootstrap combines process-policy relaxation, a .NET SecurityProtocol bitmask (-bor 3072 for TLS 1.2), WebClient.DownloadString and Invoke-Expression (iex). These download and execute code immediately; do not run the historical chain blindly. Follow current official setup and review installer provenance separately. Existing WinGet or official vendor installers may suffice. The old Chocolatey 0.10.15 output is not a current version recommendation. choco install installs reviewed packages; choco upgrade updates or can install missing packages; choco info queries package metadata; packages.config is XML manifest. RefreshEnv refreshes supported shell environment variables; a new terminal often suffices. The source installs python, vscode, git, wsl2, openssh and openvpn, but do not reinstall working tools. Approval label alone does not establish trust.

## Terminal and WSL2
Windows Terminal is a GUI terminal emulator hosting CMD, PowerShell and Bash. Shell syntax differs. WSL2 runs a real Linux kernel inside a managed lightweight VM using Windows virtualization technology, contrary to the source's claim that it uses no hypervisor. No VirtualBox is required. Microsoft supports wsl --install for new compatible systems; existing distributions should not be reinstalled. wsl --status and wsl --list --verbose inspect current environment. Source lists Ubuntu 18.04/20.04/24.04, openSUSE, SLES, Kali, Debian, Fedora Remix, Pengwin and Alpine; availability and maintenance differ. Use wsl --list --online and vendor docs for current choices. bash enters default Linux environment; wsl -d selects actual distro. /mnt/c exposes Windows filesystem; WSL is not a sandbox for unknown code. Existing Ubuntu and Docker remain intact.

## Security configurations
Source proposes Defender exclusions for Chocolatey temporary downloads, repository folders and scripts. Exclusions reduce protection. Do not disable antivirus, add these exclusions, or restore flagged tools on the personal host. Stop and review detections/provenance. For authorized specialist testing, use separately managed disposable lab VM, private networking, no personal data/host mounts, approval and recovery plan. Get-MpComputerStatus can inspect antivirus health without changing settings.

## Automation and Git
Source script uses Write-Host, allowGlobalConfirmation, choco upgrade, then disables confirmation. A failed script can leave global changes; avoid toggling this feature, force flags and unattended installs. The 16 package entries (wsl2, python, git, vscode, openssh, openvpn, netcat, nmap, wireshark, burp-suite-free-edition, heidisql, sysinternals, putty, golang, neo4j-community, openjdk) are explained in the catalog. Inventory and review each individually; record native exit code and validate actual version after approved changes. Source clones an authentication-assessment repository; cloning is not executing. Use benign documentation repository for practice, inspect provenance, revision and license. No credential spraying or exploit execution.

## Testing VMs and recovery
Source suggests snapshots at historical Windows patch levels. Use licensed isolated guests and benign compatibility checks; unsupported guests should remain offline. KB means Knowledge Base identifier; Microsoft Update Catalog packages must match OS/build/architecture. Snapshot restore can discard later work and revert security updates; maintain independent backups. Source lists Chocolatey, MediaCreationTool.bat, HeiDoc Windows ISO tool and Rufus for older media. Prefer official supported Microsoft media; third-party historical media sources not independently validated. Rufus writes boot media and can overwrite selected USB; no USB or OS installation required.

## Status
No mandatory question or graded practical. +10 displayed, not verified earned. Optional exercises only in GitHub. No host installation, update, restart, security modification, network connection or VM changes performed. Next Section 6/22.

## Research references (December 12, 2026)
- [Windows 10 lifecycle](https://learn.microsoft.com/en-us/lifecycle/announcements/windows-10-end-of-support)
- [Windows 11 requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements)
- [PowerShell execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)
- [PSWindowsUpdate](https://www.powershellgallery.com/packages/PSWindowsUpdate)
- [Chocolatey setup](https://docs.chocolatey.org/en-us/choco/setup/) and [install](https://docs.chocolatey.org/en-us/choco/commands/install/)
- [WSL architecture](https://learn.microsoft.com/en-us/windows/wsl/about), [install](https://learn.microsoft.com/windows/wsl/install), [commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
- [Terminal](https://learn.microsoft.com/windows/terminal/install), [OpenSSH](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-overview), [WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget)
- [Defender exclusion risks](https://learn.microsoft.com/en-us/defender-endpoint/common-exclusion-mistakes-microsoft-defender-antivirus)
- [Windows release information](https://learn.microsoft.com/en-us/windows/release-health/release-information) and [Update Catalog](https://www.catalog.update.microsoft.com/)
