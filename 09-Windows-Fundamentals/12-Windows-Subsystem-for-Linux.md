# 12 — Windows Subsystem for Linux (WSL)

Module 09 | Section 12/15 | December 1, 2026 | No questions supplied.

[Module index](README.md) · [Architecture](Guides/WSL-Architecture.md) · [Filesystem interoperability](Guides/WSL-Filesystem-and-Interop.md) · [Command reference](Tools/16-WSL-Commands.md) · [Offline explorer](Assets/12-WSL-Interactive.html)

## Mandatory homework

No mandatory or optional questions appear in the supplied section. No installation, reconfiguration or practical submission is required. The learner already uses Windows 11, Ubuntu 24.04 and WSL2; this is prior reported environment information, not a live inventory.

## Source concepts

WSL allows Linux binaries, Bash and tools such as Ruby, sed, awk and grep to run alongside Windows. The lesson discusses Windows 10 and Windows Server 2019, historical optional-feature enablement, Microsoft Store or manual distribution installation, the legacy bash.exe launcher, Linux root directory structure, Windows volume access through /mnt, and uname -a. Modern WSL is also supported on Windows 11 and eligible Windows Server releases. WSL2 was announced in May 2019 and became generally available with Windows 10 version 2004 in May 2020. Its managed VM uses a real Linux kernel and virtualization technology. WSL1 translates Linux system calls to Windows kernel operations without that Linux kernel. This clarification separates original source chronology from modern context.

![Original framed WSL diagrams](Assets/12-WSL.svg)

| Feature | WSL1 | WSL2 |
|---|---|---|
| Kernel | Linux syscall translation on Windows | Real Linux kernel |
| Virtualization | Not required | Managed lightweight VM |
| Linux syscall compatibility | More limited | Broad |
| Linux filesystem workloads | Generally slower | Generally faster |
| Cross-OS file workloads | Can be faster | May be slower |
| Docker Linux containers | Limited | Supported with appropriate Docker setup |

WSL2 is suitable for the existing study environment; no conversion is needed. Windows and Linux applications remain distinct processes and execution contexts. WSL is not dual boot, and is not an isolated malware-analysis sandbox.

## Historical versus modern installation

Supplied historical administrator command:
~~~powershell
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux
~~~
This enables the optional subsystem component; WSL2 setup can require virtualization support, Virtual Machine Platform and an appropriate kernel, depending on Windows version and packaging. The source then describes installing a distribution from Microsoft Store or manually extracting a supported distribution. Modern Microsoft installation reference:
~~~powershell
wsl --install
~~~
These commands are reference only: do not reinstall a functioning environment. Modern WSL can be serviced separately from the OS; distribution package updates and WSL kernel updates are distinct. No update or installation executed.

## Discover the existing environment

From Windows PowerShell:
~~~powershell
wsl --list --verbose
wsl --status
wsl --version
wsl --help
~~~
-l -v is shorthand for --list --verbose. The VERSION column indicates WSL1 or WSL2 for a distribution, not the WSL application release or Ubuntu version. --status shows general configuration; --version reports component versions in supported WSL versions, and may be unavailable in older inbox WSL. --help lists supported options. Example (fictional distribution name and state):
~~~text
  NAME            STATE           VERSION
* Ubuntu-24.04    Running         2
~~~
Use the exact name listed on the actual machine. The star marks the default distribution. Launch default distribution with wsl, named distro with wsl -d Ubuntu-24.04 only if that exact name is present. bash.exe is a legacy launcher discussed by the lesson; wsl.exe is the modern general entry point. Exit returns to the invoking shell, not necessarily shutting down the distro. Windows PowerShell ls can be a Get-ChildItem alias, unlike Linux ls. The source shows PowerShell-style prompts for Linux commands; run those commands inside Bash or prefix with wsl in PowerShell.

From Bash:
~~~bash
uname -a
uname -r
cat /etc/os-release
pwd
whoami
ls /
~~~
uname -a gives kernel name, hostname, kernel release, build metadata and architecture information, not the full distribution release. uname -r gives kernel release; /etc/os-release identifies the distribution. The supplied example Linux WS01 4.4.0-18362-Microsoft ... x86_64 GNU/Linux is characteristic of historical WSL1; do not assume it matches the current WSL2 kernel. The lesson's directory listing contains apparent formatting errors; the canonical directory names below are original supplemental explanation, not a claim about the exact source output.

## Linux filesystem

| Directory | Typical purpose |
|---|---|
| / | Root of Linux filesystem |
| /bin, /sbin | Essential commands (may be symlinks into /usr) |
| /boot | Boot-related files when applicable |
| /dev | Device interfaces |
| /etc | System configuration |
| /home | User home directories |
| /root | Root user's home |
| /lib, /lib64, /lib32, /libx32 | Libraries, where available |
| /media, /mnt | Mount locations |
| /opt | Optional software |
| /proc, /sys | Kernel/process interfaces |
| /run | Runtime data |
| /srv | Service data |
| /tmp | Temporary files |
| /usr | User-space programs and libraries |
| /var | Variable data such as logs |
| /snap | Snap mount directory when present |
| /init | WSL integration process/file where present, not a universal Linux directory |

Directory availability varies by distribution, architecture and configuration. Ubuntu may merge /bin and /sbin into /usr. Read-only ls -la / displays actual contents.

## Windows and Linux filesystem interoperability

WSL commonly auto-mounts Windows fixed drives through DrvFs beneath /mnt: C:\ becomes /mnt/c; D:\ becomes /mnt/d if present and mounted. The lesson says C$; technically C$ is a Windows administrative SMB share, whereas /mnt/c is a local drive mount, not a connection to that share. Mount settings can change the path. Examples:
~~~text
C:\Users\DemoUser\Documents  -> /mnt/c/Users/DemoUser/Documents
C:\unitrack-new              -> /mnt/c/unitrack-new
C:\protrack-mx               -> /mnt/c/protrack-mx
~~~
Project paths are prior reported locations, not inspected current directories.

~~~bash
ls /mnt
ls /mnt/c
ls "/mnt/c/Program Files"
wslpath -u 'C:\Users\DemoUser\Documents'
wslpath -w '/mnt/c/Users/DemoUser/Documents'
~~~
-u converts to Unix path, -w to Windows path. Quote names containing spaces. Linux distribution files can be browsed from Windows with \\wsl.localhost\<DistroName>\home or \\wsl$\<DistroName>\home (supported versions); use actual distro name. Inside Bash, explorer.exe . opens the current directory in Windows Explorer when interop is enabled. Do not manipulate distro filesystem backing files directly in AppData. Keep Linux-intensive project builds in Linux storage, and Windows-native project tools with Windows files where suitable. Do not move existing projects for this lesson. Linux chmod on Windows mounts does not necessarily behave like native ext4 permissions; Windows ACLs and mount metadata matter. Linux root does not automatically confer Windows administrative privileges.

## Running commands across operating systems

PowerShell:
~~~powershell
wsl uname -a
wsl ls /
wsl cat /etc/os-release
~~~
Bash:
~~~bash
pwd
ls -la
ip -br addr
ip route
command -v grep sed awk curl ssh
~~~
wsl executes a Linux command in the default distribution. command -v checks tool availability without installing anything. If a command is missing, only note it; not required for this section. WSL interop can invoke Windows executables from Linux when enabled. Windows and Bash use different quoting, path and pipeline syntax. Use correct shell.

## Supplemental networking and security

WSL2 commonly uses NAT networking; supported Windows versions can use mirrored networking when configured. Addressing, routing, VPN compatibility, localhost forwarding and firewall behavior depend on configuration. WSL networking is not proof of VPN connectivity. Earlier HTB exercises used Ubuntu WSL2 and a VPN tunnel; do not assume it remains active. Read-only inventory:
~~~bash
ip -br addr
ip route
~~~
No current network or tunnel status verified. No changes to VPN, routing, firewall, packages or network settings. Keep Windows/WSL patched using approved maintenance, review downloaded scripts, protect credentials, use least privilege and avoid exposing lab services to unrelated networks. WSL integration with host files makes it unsuitable as a presumed safety boundary for unknown executables. Never copy sensitive host or lab data into public repos.

## Professional application

For the existing UniTrack Windows PowerShell/Python environment and ProTrack-MX development workflow, WSL can complement Linux command-line testing without changing project locations or runtime. Use existing Bash tools for authorized labs and text processing, and Windows PowerShell for native Windows inspection. Separate Windows and Linux virtual environments and dependencies; avoid sharing incompatible Python virtual environments or node_modules across platforms. This is supplemental guidance, not a change to either project.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Microsoft WSL overview](https://learn.microsoft.com/en-us/windows/wsl/about)
- [Comparing WSL versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions)
- [Installation](https://learn.microsoft.com/en-us/windows/wsl/install)
- [Manual installation](https://learn.microsoft.com/en-us/windows/wsl/install-manual)
- [Basic commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
- [Filesystem interoperability](https://learn.microsoft.com/en-us/windows/wsl/filesystems)
- [Networking](https://learn.microsoft.com/en-us/windows/wsl/networking)
- [File permissions](https://learn.microsoft.com/en-us/windows/wsl/file-permissions)

Overview, version comparison and command references checked December 1, 2026. Other links are additional official reading.

## Questions and Answers

No mandatory or optional questions were supplied. No submissions required. Documentation completed; platform Mark Complete & Next remains a separate learner action. No installations, updates, live system commands, network connections or changes made. Next: Section 13.
