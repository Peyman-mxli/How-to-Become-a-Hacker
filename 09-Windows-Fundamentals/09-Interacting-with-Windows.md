# 09 — Interacting with the Windows Operating System

Module 09 | Section 9/15 | December 1, 2026 | Two mandatory +20 questions; acceptance pending.

[Module index](README.md) · [CMD guide](Tools/11-Windows-CMD.md) · [PowerShell guide](Tools/12-PowerShell-Fundamentals.md) · [Execution policy guide](Guides/PowerShell-Execution-Policy.md) · [Offline explorer](Assets/09-Windows-Interaction-Interactive.html)

## Mandatory answers first

1. ifconfig
2. Unrestricted

Four published walkthroughs explicitly agree on both values. The supplied theoretical Get-ExecutionPolicy -List example shows RemoteSigned at LocalMachine; that is not the published target value. Actual assigned host may vary; read-only verification commands below. No live query or acceptance verified.

## GUI and Remote Desktop

The supplied lesson traces the GUI to late-1970s Xerox PARC research and subsequent adoption by Apple and Microsoft. Earlier experimental interfaces also existed. GUI means graphical user interface: visual controls and point-and-click operation reduce the need to memorize commands. Administrators use graphical consoles for Active Directory, IIS and database management, among other work. Visual interfaces are useful for discovering settings and troubleshooting; repeatable CLI commands are generally better for bulk operations, audit records and automation.

![Original framed diagrams](Assets/09-Windows-Interaction.svg)

RDP (Remote Desktop Protocol) connects a client to a Windows remote desktop service over a network. Default port is 3389 (TCP and supported UDP transport). A remote interactive session is distinct from SMB network access. A VPN or approved Remote Desktop Gateway can restrict exposure; avoid directly exposing RDP to the public internet. Enforce authorization, network-level authentication and supported security policies. On Windows, mstsc.exe opens the built-in client; no extra software required. RDP was covered earlier in Module 09. No connection performed.

## Command Prompt (CMD)

cmd.exe is the Windows command interpreter, typically C:\Windows\System32\cmd.exe. Open from Start, Win+R cmd, or executable. Supports interactive commands, .bat/.cmd files, text pipelines, environment variables and conventional Windows utilities. PowerShell can launch many of these tools but parsing differs. Do not confuse a terminal application hosting a shell with the shell itself.

~~~cmd
help
help schtasks
schtasks /?
ipconfig /?
~~~
help lists command descriptions; command-specific /? is common for native Windows executables. The lesson's historical help includes ASSOC (file associations), ATTRIB (attributes), BREAK (legacy CTRL+C behavior), BCDEDIT (boot configuration), CACLS (legacy ACL utility; prefer icacls), CALL (call batch program), CD/CHDIR (directory), CHCP (code page), CHKDSK (disk check), CHKNTFS (boot-time disk checking), CLS (clear display), CMD (new interpreter), COLOR (console colors), COMP (compare files), COMPACT (NTFS compression), CONVERT (filesystem conversion), COPY (copy files). Several can change sensitive system settings; no modifications required.

### Scheduled tasks

schtasks /Create creates, /Delete removes, /Query lists, /Change changes settings, /Run requests execution, /End stops running task, /ShowSid displays a task-derived SID, /? displays help. Historical source supports local/remote management subject to authorization. Use read-only inspection:
~~~cmd
schtasks /Query /FO LIST /V
~~~
/FO LIST sets list format; /V verbose. Inspect approved task name, account, schedule and action. Do not create, run, delete or change tasks for this homework.

### Network configuration

~~~cmd
ipconfig
ipconfig /all
ipconfig /displaydns
~~~
ipconfig summarizes adapter configuration; /all includes details such as DHCP, DNS, MAC and addresses; /displaydns displays DNS resolver cache. Treat output as potentially sensitive. Historical help also lists /allcompartments (network compartments), /release and /renew (IPv4 DHCP release/renewal), /release6 and /renew6 (IPv6 DHCP), /flushdns (clear resolver cache), /registerdns (refresh registration), /showclassid and /setclassid (DHCP class IDs), /showclassid6 and /setclassid6 (IPv6 class IDs). Adapter arguments can accept wildcards in supported cases. These state-changing options are described, not executed: releasing an address can interrupt remote connectivity. No network changes needed.

## PowerShell architecture

Windows PowerShell 5.1 uses .NET Framework; modern PowerShell 7 uses modern cross-platform .NET. Check $PSVersionTable for actual version; no upgrade or installation needed. Both provide an interactive shell and scripting environment. Cmdlets generally follow Verb-Noun naming and return .NET objects, preserving properties through native PowerShell pipelines. External programs generally return text, with special cases for stream handling. CMD commonly works with text streams. Cmdlets are not limited to built-in commands; modules and functions extend capabilities.

~~~powershell
$PSVersionTable
Get-ChildItem
Get-ChildItem -Path "$HOME\Documents"
Get-ChildItem -Path "$HOME\Documents" -Recurse
Get-ChildItem -LiteralPath "$HOME\Documents" -File |
    Select-Object Name, Length, LastWriteTime
~~~
Get-ChildItem lists child items; -Path accepts wildcard patterns; -LiteralPath treats characters literally; -Recurse descends through directories; -File selects files. The source examples use Administrator Documents/Downloads; use accessible owned paths instead. Tab completion can reveal valid parameter names. Recursion may be slow or encounter access-denied errors; narrow scope. Illustrative object pipeline: Get-ChildItem creates FileInfo objects, Where-Object selects matching objects, Select-Object chooses properties, Format-Table displays at the end. Use formatting only at the end of processing. No files modified.

~~~powershell
Get-ChildItem -LiteralPath "$HOME\Documents" -File |
    Where-Object { $_.Length -gt 1024 } |
    Select-Object Name,Length
~~~
$_ is current pipeline object, -gt means greater than, Length is bytes. Compare with CMD dir output, which is display text.

## Aliases

Alias is an alternative command name, not a new implementation. Source examples include cd/sl -> Set-Location, ls/gci -> Get-ChildItem, % -> ForEach-Object, ? -> Where-Object, ac -> Add-Content, cat -> Get-Content, chdir -> Set-Location, clc -> Clear-Content, clear -> Clear-Host, clhy -> Clear-History, cli -> Clear-Item, clp -> Clear-ItemProperty, asnp -> Add-PSSnapin and CFS -> ConvertFrom-String (legacy availability varies). Aliases differ across editions, platforms and profiles; always verify command resolution. Use full cmdlet names in shared scripts. Some aliases overlap with executable names (sc.exe vs sc in Windows PowerShell).

~~~powershell
Get-Alias
Get-Alias -Name cd
Get-Alias -Definition Get-ChildItem
Get-Alias -Definition ipconfig.exe
Get-Alias | Where-Object { $_.Definition -like '*ipconfig*' } |
    Select-Object Name,Definition
Get-Command ipconfig.exe
~~~
-Name searches alias name; -Definition looks up command being referenced; wildcard filter also handles full executable paths. Target-specific ifconfig is not a universal built-in Windows alias. It was configured on the training host. No alias needs creating to answer homework.

The source demonstrates a temporary custom alias:
~~~powershell
New-Alias -Name Show-Files -Value Get-ChildItem
Get-Alias -Name Show-Files
~~~
Optional local session example only; assumes name unused. New-Alias creates a mapping in scope, not a persistent configuration unless saved through a profile or another mechanism. No alias created in this work.

## Help and discovery

~~~powershell
Get-Command -Name Get-ChildItem
Get-Help Get-ChildItem
Get-Help Get-ChildItem -Examples
Get-Help Get-ChildItem -Online
Get-Help Get-AppPackage
~~~
Get-Command discovers commands and metadata. Get-Help displays local or generated help; -Examples shows examples if available; -Online opens online docs. Update-Help downloads help where supported and may need network/elevation depending on module location. No need to download help for the exercise. The source shows Get-AppPackage as alias of Get-AppxPackage and partial help when detailed files are missing. Module availability is version/platform-dependent.

## Scripts, ISE and modules

Windows PowerShell ISE is a legacy graphical editor/console for Windows PowerShell; it does not host PowerShell 7. VS Code is already available in the learner's environment; no need to install anything. Scripts use .ps1; script modules often use .psm1 and manifests .psd1. Inspect and trust source before running code. The supplied lesson mentions PowerView, local script invocation, in-memory download-and-execute and importing its functions. For learning the same concepts without external scripts, use a locally authored harmless example. Do not download and immediately execute unreviewed code, weaken policy or load reconnaissance modules to answer these questions. Invocation of a script with .\ runs in script scope, while dot sourcing explicitly affects current scope; importing a module exposes exported commands in its import scope. Exact behavior depends on the file type and exports.

Original example content for a locally reviewed file Show-Inventory.ps1 (illustrative only):
~~~powershell
Get-ChildItem -LiteralPath "$HOME\Documents" -File |
    Select-Object Name,Length
~~~
If local policy and authorization permit, run a reviewed local script using .\Show-Inventory.ps1. No file is created or executed here. Built-in inventory avoids any need for PowerView:
~~~powershell
Get-LocalGroup | Select-Object Name,SID
Get-Module | Select-Object Name,ExportedCommands
Get-Module -ListAvailable | Select-Object Name,Version
Get-Command -Module Microsoft.PowerShell.Management
~~~
Source historical group sample includes docker-users, __vmware__, Access Control Assistance Operators and Administrators; machine-specific SIDs are not needed. Get-LocalGroup requires supported LocalAccounts module (on 64-bit Windows, unavailable in 32-bit PowerShell). Get-Module lists loaded modules; -ListAvailable discovers available modules. Source example includes Appx, Microsoft.PowerShell.LocalAccounts, Management, Utility and PSReadLine. Import-Module loads an approved module, subject to policy. Do not assume importing an arbitrary .ps1 is equivalent to a conventional .psm1 module. A module can execute initialization code; review provenance and signatures. No modules imported/downloaded.

## Execution policy

Execution policy controls conditions under which PowerShell loads configuration and runs scripts. Microsoft explains it is a safety feature, not a security boundary against determined users. It does not replace access control, signed code verification, application control or endpoint protection. Scope and edition matter.

| Policy | Meaning |
|---|---|
| AllSigned | Scripts and configuration files require trusted signatures, including locally written scripts; unfamiliar publishers may prompt |
| Bypass | No execution-policy blocking or prompts |
| Default | Platform-dependent default; consult actual version |
| RemoteSigned | Locally authored scripts may be unsigned; internet-origin scripts generally require trusted signature unless origin metadata no longer applies |
| Restricted | Interactive commands allowed; script execution blocked |
| Undefined | No explicit policy at this scope |
| Unrestricted | Unsigned scripts may run; Windows warns for files from outside local intranet zone |

Windows client/server defaults and all-Undefined behavior depend on edition/version: commonly Restricted on Windows client and RemoteSigned on Windows Server. On non-Windows modern PowerShell, reported Unrestricted behaves effectively like Bypass because Windows security zones are absent. Do not treat a displayed value as evidence that a script is safe.

### Scope precedence (highest to lowest)

1. MachinePolicy — Group Policy for computer.
2. UserPolicy — Group Policy for user.
3. Process — current PowerShell process.
4. CurrentUser — current user.
5. LocalMachine — all users of machine for applicable shell/configuration.

First defined policy in precedence order determines effective policy. Not the most restrictive policy automatically. Group Policy overrides lower scopes. Process scope is temporary. LocalMachine is a named scope, not necessarily the effective policy. Windows PowerShell and modern PowerShell may have different settings.

~~~powershell
Get-ExecutionPolicy
Get-ExecutionPolicy -List
Get-ExecutionPolicy -Scope LocalMachine
~~~
Source example before process change:
~~~text
MachinePolicy Undefined
UserPolicy    Undefined
Process       Undefined
CurrentUser   Undefined
LocalMachine  RemoteSigned
~~~
Source later shows Process Bypass while LocalMachine remains RemoteSigned. This illustrates scope precedence and temporary process settings; no policy change or bypass command is needed for homework. A configured Group Policy would take precedence. Do not relax execution policy to execute unreviewed scripts. The target-specific published LocalMachine answer is Unrestricted. Read-only query verifies it, not Set-ExecutionPolicy. No policy changed.

## Defensive application

For hypothetical UniTrack and ProTrack-MX deployment and support, GUI suits interactive troubleshooting; PowerShell read-only object inventories make repeatable audit evidence. Use full cmdlet names, approved local scripts, structured output, least privilege and documented policy. Protect secrets and avoid publishing target-specific logs or credentials. Distinguish observed outputs from source examples. No actual project changes.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [schtasks](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks) · [ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [PowerShell 101](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/01-getting-started)
- [Aliases](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_aliases) · [Get-Alias](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-alias)
- [Execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies) · [Get-ExecutionPolicy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-executionpolicy)
- [HTB free learning](https://www.hackthebox.com/hacker/htb-for-beginners) · [Publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)
What is the alias set for the ipconfig.exe command?

~~~text
ifconfig
~~~
Read-only verification: Get-Alias -Definition ipconfig.exe. Published lab output shows ifconfig -> ipconfig.exe. This is a lab-specific mapping.

### Question 2 (+20)
Find the Execution Policy set for the LocalMachine scope.

~~~text
Unrestricted
~~~
Read-only verification: Get-ExecutionPolicy -Scope LocalMachine. The theoretical lesson example shows RemoteSigned, whereas published workstation results show Unrestricted. Do not change policy to match an answer.

**Sources for both:** [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md), [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/), [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals), [poushali-m](https://github.com/poushali-m/htb-writeups/blob/main/windows-fundamentals/README.md). Each explicitly reports both answers, checked December 1, 2026. Official Microsoft documentation verifies query semantics, not target values.

**Verification:** Four corroborating public walkthroughs; actual assigned instance and submission acceptance pending. No live connection, script execution, policy modification, installation or earned XP claimed. Temporary credentials and endpoint excluded. Next: submit, Mark Complete & Next, Section 10.
