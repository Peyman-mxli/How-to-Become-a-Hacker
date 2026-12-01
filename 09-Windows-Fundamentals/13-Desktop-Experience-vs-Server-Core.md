# 13 — Desktop Experience vs. Server Core

Module 09 | Section 13/15 | December 1, 2026 | No questions supplied.

[Module index](README.md) · [Architecture and compatibility](Guides/Server-Core-Architecture.md) · [Installation decision guide](Guides/Windows-Server-Installation-Decision.md) · [Command reference](Tools/17-Server-Core-and-SConfig.md) · [Offline explorer](Assets/13-Server-Core-Interactive.html)

## Mandatory homework

No mandatory or optional questions are present in the supplied section. No server installation, VM creation, license purchase, RSAT download, configuration change or remote connection is required.

## Original lesson concepts

Server Core debuted in Windows Server 2008 as a minimal server installation. The lesson contrasts its reduced disk and memory requirements, fewer local graphical components and reduced potential attack surface with the full Desktop Experience. Core may be harder for administrators unfamiliar with command-line management. Business requirements, workload compatibility and staff skills should drive the choice. Core does not mean that every graphical program is absent. The supplied examples include Registry Editor, Notepad, System Information, Windows Installer, Task Manager, PowerShell and selected Sysinternals utilities (Active Directory Explorer, Process Explorer, Process Monitor and TCPView). Availability is version-, dependency- and tool-specific; the source is historical, not a universal support guarantee.

![Original framed diagrams](Assets/13-Server-Core.svg)

| Factor | Server Core | Desktop Experience |
|---|---|---|
| Interface | Command-line-first, no standard desktop shell | Full graphical desktop |
| Resource use | Typically lower | Typically higher |
| Potential attack surface | Fewer installed components | More installed components |
| Administration | PowerShell, CMD, SConfig, approved remote tools | GUI, PowerShell, CMD, remote tools |
| Compatibility | Check required roles and applications | Broader local graphical compatibility |
| Skill requirements | Automation and remote administration skills | Familiar GUI may reduce learning curve |

Less software can reduce exposure and maintenance, but Core is not inherently immune to attack. Running roles, patches, access controls and network configuration remain important. No fixed memory/disk savings claimed without workload measurements.

## Installation choice and lifecycle

The supplied lesson correctly says that Windows Server 2019 does not support switching between Core and Desktop Experience after installation. Microsoft's current installation-options documentation covers Server 2016, 2019, 2022 and 2025 and confirms that changing installation experience requires a clean installation. Some older releases supported conversion. Standard and Datacenter are editions; Core and Desktop Experience are installation experiences, not equivalent to editions. Example installer choices: Windows Server Standard, Standard with Desktop Experience, Datacenter, Datacenter with Desktop Experience. Verify version, edition and compatibility first. Changing to the other experience requires a planned reinstall or migration with backup, recovery and downtime planning. No actual installation.

## Application availability — source table (historical baseline)

| Application | Server Core | Desktop Experience |
|---|---|---|
| Command prompt | Available | Available |
| PowerShell / Microsoft .NET | Available | Available |
| Regedit | Available | Available |
| Diskmgmt.msc | Not available | Available |
| Server Manager | Not available | Available |
| Mmc.exe | Not available | Available |
| Eventvwr | Not available | Available |
| Services.msc | Not available | Available |
| Control Panel | Not available | Available |
| Windows Explorer | Not available | Available |
| Taskmgr | Available | Available |
| Internet Explorer or Edge | Not available | Available |
| Remote Desktop Services | Available | Available |

This reproduces the lesson's classification, not a current universal support matrix. .NET versions and graphical applications have separate requirements; browser availability depends on server release. The Remote Desktop Services row must not be interpreted as every RDS role service being supported. Remote Desktop for administration is distinct from a full RDS deployment.

### Supplemental verified clarification: Application Compatibility Feature on Demand (FOD)

Microsoft documents optional Server Core compatibility components starting with Server 2019. These include MMC, Disk Management, Event Viewer, Device Manager, File Explorer, Performance Monitor, Resource Monitor and Windows PowerShell ISE. Hyper-V Manager and Task Scheduler are listed starting with Server 2022. Some tools need additional roles or components. FOD adds selected tools and binaries, not the full Desktop Experience. It does not guarantee compatibility for every GUI application or server product. Internet Explorer is a historical example, not a recommended modern browser. Check exact product support. No FOD installed.

The supplied lesson names System Center Virtual Machine Manager 2019, Data Protection Manager 2019, SharePoint Server 2019 and Project Server 2019 as applications that cannot run on Core. Treat those statements as the source's version-specific examples, not current verification of later releases or of every agent/server role. Always consult each product's support matrix before deployment. Do not assume that a product's management server and managed hosts share identical requirements.

## SConfig — Server Configuration

The source shows SConfig as a numbered text menu and describes its older VBScript/WScript implementation. Microsoft's current documentation states that starting in Windows Server 2022, SConfig is PowerShell-based and normally launches automatically on Core after sign-in. Earlier releases use SConfig.cmd. It is also available on supported Desktop Experience installations. Local administrator rights are required. SConfig can run locally or in an RDP session, but not in a remote PowerShell session. Menu numbering and exact capabilities vary by release.

~~~powershell
SConfig
~~~
Historical CMD launcher:
~~~cmd
SConfig.cmd
~~~
Reference only for an appropriate Windows Server machine; do not expect this utility on Windows 11 client. No menu actions required.

| Configuration area | Purpose |
|---|---|
| Domain/workgroup | Review or configure membership |
| Computer name | Identify or rename host |
| Local administrators | Manage approved administrator accounts |
| Remote management | Inspect or configure administrative connectivity |
| Update settings | Review servicing configuration |
| Install updates | Approved patch maintenance |
| Remote Desktop | Review or configure administrative RDP |
| Network settings | Review or configure IP/DNS |
| Date/time | Review time settings |
| Activation | Windows licensing/activation |
| Sign out, restart, shutdown | Session and system lifecycle |

Changing network settings, membership, update behavior or remote access can interrupt service. Use approved change control and recovery plans. Do not choose state-changing options for this lesson. Original source screenshot: https://cdn.services-k8s.prod.aws.htb.systems/content/modules/49/sconfig.png

## Administration and security

Local Core tools: CMD, PowerShell, SConfig and supported standalone programs. Remote tools: MMC snap-ins, RSAT (Remote Server Administration Tools), Server Manager, Windows Admin Center and PowerShell remoting where supported. The remote management workstation may have a GUI even when the target has none. MMC, WinRM/PowerShell remoting and RDP are different mechanisms. Connectivity, appropriate authentication, firewall policies and permissions are prerequisites. Do not enable remote services or weaken firewall policy just for study. Administrative RDP does not restore the full desktop on Core.

## Supplemental read-only inventory

On an authorized Windows Server only:
~~~powershell
Get-CimInstance Win32_OperatingSystem |
    Select-Object Caption,Version,BuildNumber
Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object ProductName,InstallationType
Get-WindowsFeature | Where-Object Installed |
    Select-Object Name,DisplayName
Get-WindowsCapability -Online |
    Where-Object Name -like 'ServerCore.AppCompatibility*' |
    Select-Object Name,State
Get-NetIPConfiguration
Get-Service | Where-Object Status -eq 'Running'
Get-WinEvent -LogName System -MaxEvents 10
Get-Volume
~~~
Get-WindowsFeature uses the ServerManager module on Windows Server; it may not exist on Windows client. Get-WindowsCapability reads capability inventory, may need elevation, and the relevant FOD applies to supported Core versions. InstallationType is a registry inventory value; interpret with OS product details. No actual queries performed.

CMD equivalents for basic inspection:
~~~cmd
hostname
ipconfig /all
systeminfo
sc.exe query
~~~
No changes, restarts, installations, or remote access. Outputs are potentially sensitive.

## Decision guide

First verify workload support for exact OS release, roles, applications, agents and dependencies. If unsupported on Core, choose Desktop Experience or redesign the workload. If only a particular management tool is needed, check approved remote management or FOD instead of assuming full GUI is necessary. Evaluate operator skill, remote access resilience, recovery requirements, disk/memory constraints and security baseline. If Core is supported and operationally manageable, favor its smaller footprint. If required graphical software or recovery workflow needs Desktop Experience, use that option and harden it. Reassess with representative workload testing, not synthetic percentage claims.

Examples: hypothetical supported DNS/file server with experienced remote operators -> Core candidate; application explicitly requiring full GUI -> Desktop Experience; unknown third-party requirements -> validate before choosing. These examples are recommendations conditional on compatibility, not guaranteed role availability.

## Application to existing projects

For hypothetical Windows hosting of UniTrack (Flask) or ProTrack-MX (React/Supabase), a server does not automatically require a full graphical desktop. Check supported deployment runtime, dependencies, monitoring, backup and administration. The existing development environments are unchanged; no migration or Windows Server purchase is proposed. Use PowerShell and CIM skills already studied to create repeatable inventory. Core still needs patching, least privilege, protected credentials, firewall review, logging and recovery procedures.

## Official references

Checked December 1, 2026:
- [Installation options](https://learn.microsoft.com/en-us/windows-server/get-started/install-options-server-core-desktop-experience)
- [Application Compatibility FOD](https://learn.microsoft.com/en-us/windows-server/get-started/server-core-app-compatibility-feature-on-demand)
- [SConfig](https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-sconfig)

Additional official reading:
- [What is Server Core?](https://learn.microsoft.com/windows-server/administration/server-core/what-is-server-core)
- [Manage Server Core](https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-manage)
- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)

## Questions and Answers

No mandatory or optional questions were supplied in Section 13. No answers to submit. Documentation completed; platform Mark Complete & Next is a separate learner action. No Windows Server installation, configuration changes, remote connection or live command execution. Next: Section 14.
