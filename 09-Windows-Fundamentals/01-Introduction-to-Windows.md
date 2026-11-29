# 01 — Introduction to Windows

Module 09 / Section 1 of 15 | Studied November 29, 2026 | Four required questions, +20 each displayed. Submission pending.

[Module index](README.md) · [Official lesson](https://academy.hackthebox.com/course/preview/windows-fundamentals) · [WMI/CIM guide](Tools/01-WMI-CIM.md) · [RDP guide](Tools/02-RDP-Clients.md) · [Offline explorer](Assets/01-Windows-Interactive.html)

## Mandatory answers at a glance

19041 (published candidate; older lab 18362), 1996 (Microsoft), 1985 (historical), Windows 10 (published candidate). Verify the assigned workstation before treating its build and edition as observed evidence.

## Operating system and security

Windows manages users, applications, processes, services, memory, hardware, file access and network I/O. Understanding both Linux and Windows supports authorized assessments of on-premises and cloud infrastructure. Applications use OS APIs; the kernel and drivers manage privileged operations and hardware; the OS enforces security boundaries. Inventory systems before evaluating vulnerabilities; a version alone does not establish exploitability.

![Original framed panels: architecture, historical evolution, build anatomy and remote desktop](Assets/01-Windows-Architecture.svg)

## History and enterprise features

| Year | Desktop or embedded milestone | Significance |
|---|---|---|
| 1985 | Windows 1.0, November 20 | Graphical shell for MS-DOS |
| 1993 | Windows NT 3.1 | NT family and enterprise server architecture |
| 1995 | Windows 95 | Integrated DOS/Windows consumer environment, Start menu, taskbar, Internet networking; Internet Explorer was separately distributed at launch in Plus! |
| 1996 | Windows CE | Embedded and handheld computing; first handheld devices commercially available in November |
| 2000 | Windows 2000 | Enterprise NT generation |
| 2001 | Windows XP | Broader consumer adoption of NT |
| 2007 | Windows Vista | New security and UI architecture |
| 2009 | Windows 7 | Consumer and enterprise desktop |
| 2012 | Windows 8 | New interface; 8.1 followed |
| 2015 | Windows 10 | Historical lab platform |
| 2021 | Windows 11 | Modern desktop, hardware-backed security requirements |

Earlier desktop versions offered File Manager, Program Manager and Print Manager. Editions vary by consumer and enterprise requirements.

| Server generation | Relevant features |
|---|---|
| NT 3.1 Advanced Server (1993) | Centralized network administration; later NT releases brought IIS and administrative wizards |
| Windows 2000 Server | Active Directory (AD), Microsoft Management Console (MMC), dynamic volumes |
| Server 2003 | Roles, firewall, Volume Shadow Copy Service (VSS) |
| Server 2008 | Failover clustering, Hyper-V, Server Core, enhanced Event Viewer and AD |
| Server 2012 / R2 | Virtualization and centralized management |
| Server 2016 | Windows containers and security improvements |
| Server 2019 | Container/Kubernetes improvements |
| Server 2022 | Secured-core and networking improvements |
| Server 2025 | Later enterprise release |

AD centrally manages identities, computers, groups and policies; IIS hosts web applications; MMC provides administrative snap-ins; VSS supports consistent snapshots; Hyper-V runs virtual machines; failover clustering improves availability; Server Core minimizes installed components.

**Historical correction:** The supplied text reflects an earlier Server 2019 era and incorrectly groups Server 2012 end of support with Server 2008. Microsoft lists October 2023 for Server 2012/R2 regular extended support, with separate ESU periods. Server 2008 SP2 ended regular support in January 2020. Server 2022/2025 are later releases. Consult edition-specific lifecycle pages rather than assuming all Windows 10 or Server installations are supported. Legacy apps, budgets and operational requirements may prevent upgrades. Compensating controls: segmentation, minimal access, supported updates or ESU where applicable, migration deadlines and monitoring. Historical SMBv1/EternalBlue (MS17-010) emergency patches illustrate why legacy exposure matters; disable obsolete protocols where compatible. No exploit procedure is required.

## Windows version identifiers

| OS | NT version |
|---|---|
| NT 4 | 4.0 |
| 2000 | 5.0 |
| XP | 5.1 |
| Server 2003 / R2 | 5.2 |
| Vista / Server 2008 | 6.0 |
| 7 / Server 2008 R2 | 6.1 |
| 8 / Server 2012 | 6.2 |
| 8.1 / Server 2012 R2 | 6.3 |
| 10 / Server 2016 / Server 2019 | 10.0 |
| 11 / Server 2022 / Server 2025 | 10.0 |

The last row extends the supplied table. XP x64 also uses 5.2. NT major/minor version is shared by different products. Caption, build, edition, product type and patch level must be interpreted together. In 10.0.19041, 10 is major, 0 minor and 19041 build. A cumulative-update revision is separate. Build 19041 is associated with Windows 10 version 2004; it is not a universal Windows 10 build.

## WMI and CIM

Windows Management Instrumentation (WMI) exposes managed system information and operations through classes. CIM (Common Information Model) defines a standardized management model. Windows PowerShell 5.1 supports legacy Get-WmiObject; PowerShell 7 removed this cmdlet. Prefer Get-CimInstance for new scripts on Windows.

```powershell
Get-WmiObject -Class Win32_OperatingSystem | Select-Object Version,BuildNumber
Get-CimInstance -ClassName Win32_OperatingSystem |
    Select-Object Caption, Version, BuildNumber, OSArchitecture
```

The pipe passes objects, not merely printed text. Select-Object (alias select) chooses properties; -Class or -ClassName chooses the provider class. Caption identifies product name; Version returns NT version; BuildNumber identifies OS build; OSArchitecture reports architecture.

Illustrative historical output, not a live session:

```text
Caption                     Version       BuildNumber OSArchitecture
Microsoft Windows 10 Pro    10.0.19041    19041       64-bit
```

Other read-only examples for an owned or authorized Windows host:

```powershell
$PSVersionTable.PSVersion
Get-CimInstance Win32_Process | Select-Object -First 5 Name,ProcessId
Get-CimInstance Win32_Service | Select-Object -First 5 Name,State,StartMode
Get-CimInstance Win32_BIOS | Select-Object Manufacturer,SMBIOSBIOSVersion
winver
```

Process = running program instance, service = managed background functionality, BIOS/UEFI = firmware initializing hardware and boot. WMI can also expose management methods; service changes require permissions and explicit authorization. Legacy -ComputerName supports remote WMI where authorized and configured; modern remote CIM sessions usually use WS-Management. Local CIM is not a remote WinRM connection. Do not change a lab service merely to inspect it.

## Local and remote access

Local: keyboard/mouse/display interacting directly with a device. Remote: a client communicates with an authorized remote host over a network. MSP (managed service provider) centralizes IT operations; MSSP (managed security service provider) focuses on security monitoring and response. Enterprise teams use remote management for automation, maintenance, development and incident response.

| Technology | Primary function | Typical default |
|---|---|---|
| VPN | Protected network connectivity | Protocol dependent |
| SSH | Encrypted terminal and administrative access | TCP 22 |
| FTP | File transfer; classic FTP unencrypted | TCP 21 control |
| VNC | Remote screen sharing | TCP 5900 (display 0) |
| WinRM | Windows remote management / PowerShell remoting | TCP 5985 HTTP / 5986 HTTPS |
| RDP | Interactive remote Windows desktop | TCP 3389; UDP also possible |

VPN is a network path, not a desktop session. Prefer encrypted file transfer over plain FTP. Ports are configurable; not all exposed ports represent the expected service. IP identifies a network interface/address, while a transport port selects an application endpoint. Packet routing uses the destination IP; the transport header carries ports. See Module 07 for encapsulation.

## RDP and authorized lab

RDP (Remote Desktop Protocol) uses a client/server model; the Windows host must allow incoming connections and the account must have permission. The client sends input and receives graphical/audio updates; connection security and authentication depend on configuration. Network Level Authentication (NLA) authenticates before a full desktop session is established. Do not expose RDP directly to the internet; prefer authorized VPN or gateway, firewall restrictions, verified certificates, MFA where available, least privilege and monitoring.

Windows built-in client: run `mstsc.exe`, enter the assigned target address, connect with the provided lab credentials, verify target identity, open PowerShell inside the remote desktop and run the inventory command. Use Academy VPN or Pwnbox as required. Local Windows queries show your own computer, not the lab. VPN inside WSL2 may not automatically provide Windows-side routing; use Pwnbox or a correctly configured Windows VPN if necessary. No need to enable incoming RDP on your own computer. Windows Home can run an RDP client even when it cannot act as a standard RDP host.

Linux client syntax from the lesson (placeholders, not real credentials):

```bash
xfreerdp /v:<targetIp> /u:<username> /p:<password>
```

Replace placeholders before running; prefer omitting /p and entering the password interactively if supported. /v selects target; /u account; /p password (command history and process-list exposure). Check installed clients with `command -v xfreerdp xfreerdp3`. /drive:<name>,<path> redirects a local directory into the session; leave it disabled unless necessary and approved. Remmina and rdesktop are other clients. Do not bypass certificate warnings without verifying identity. Saved .rdp profiles can contain host/user metadata and settings; stored credentials are separate and sensitive. Audit only within scope; avoid saving training passwords. No actual target, password or session identifier is committed. The supplied GIFs are referenced conceptually; original diagram panels and HTML demonstrate the underlying concepts rather than copying screenshots.

## Independent example — applying to UniTrack

A hypothetical IT workstation running a Windows-hosted development environment has a support-expired release and unnecessary inbound RDP. Inventory Caption and BuildNumber, check release support and patch status, disable unnecessary services through approved change management, require VPN/gateway for remote admin, and record evidence. Keep student data and credentials out of screenshots and logs. The same inventory approach applies to ProTrack-MX developer machines. No real project changes were performed.

## References

- [HTB official course and supplied lesson context](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Microsoft Windows CE announcement](https://news.microsoft.com/source/1996/09/16/microsoft-announces-windows-cenewest-member-of-windows-family/) and [commercial availability](https://news.microsoft.com/source/1996/11/19/microsoft-announces-broad-availability-of-handheld-pcs-with-windows-ce)
- [Windows Server 2012 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2012) · [2012 R2](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2012-r2) · [Server releases](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info)
- [Win32_OperatingSystem](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-operatingsystem) · [CIM examples](https://learn.microsoft.com/en-us/powershell/scripting/samples/getting-wmi-objects--get-ciminstance-) · [PowerShell compatibility](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/breaking-changes-ps6)
- [Microsoft RDP](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access) · [FreeRDP project](https://github.com/FreeRDP/FreeRDP) · [FreeRDP options](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface) · [Remmina](https://remmina.org/) · [rdesktop](https://www.rdesktop.org/)
- [HTB free beginner modules](https://www.hackthebox.com/hacker/htb-for-beginners) · [Publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

All four exact questions below are from the learner-supplied lesson. Free-course publication is supported by HTB's beginner resources and free-course guidelines. No live credentials are reproduced.

### Question 1 (+20): What is the Build Number of the target workstation?

```text
19041
```

Status: published candidate corroborated by [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals) and [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md), matching supplied example. [Older notes](https://github.com/luisrodrigues154/Cyber-Security/blob/master/HackTheBox_Academy/Windows_Fundamentals/notes.md) report 18362. Query BuildNumber in the actual assigned host; no live retrieval or acceptance confirmed.

### Question 2 (+20): In which year was the first version of Windows CE, developed for use in embedded systems, released?

```text
1996
```

Status: verified historically from [Microsoft announcement of retail availability](https://news.microsoft.com/source/1996/11/19/microsoft-announces-broad-availability-of-handheld-pcs-with-windows-ce); submission unverified.

### Question 3 (+20): In which year was the Windows operating system first released?

```text
1985
```

Status: supplied and [official HTB lesson](https://academy.hackthebox.com/course/preview/windows-fundamentals) state November 20, 1985; submission unverified.

### Question 4 (+20): Which Windows NT version is installed on the workstation? (i.e. Windows X - case sensitive)

```text
Windows 10
```

Status: corroborated by [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals) and [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/). Caption is stronger evidence than NT 10.0 alone. No live query or acceptance confirmed.
