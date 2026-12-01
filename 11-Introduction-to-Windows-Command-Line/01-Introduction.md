# 01 — Introduction

December 1, 2026 | Independent study notes

[Module index](README.md) · [Official course](https://academy.hackthebox.com/course/preview/introduction-to-windows-command-line)

## Learning objectives

CMD.exe and PowerShell are Windows command-line interfaces for interacting with operating system resources, applications, automation and administration. The course prepares a system administrator to develop command-line proficiency and later assist an internal red team. Windows tools, scripts and third-party utilities can support scoped reconnaissance, exploitation and data-handling exercises in later authorized training. This introduction does not teach or perform those operations. My goal is to understand commands, output, and security implications before using them.

## Shell comparison

The supplied lesson contrasts CMD's DOS heritage with PowerShell's 2006 introduction, batch and cmdlet support, aliases, pipelines, objects, scripting, ISE, .NET and platform availability. The following is my independent technically clarified comparison: the 1981 date describes DOS heritage rather than the cmd.exe executable; CMD does support pipelines, macros and scripting; native tools can run in either shell.

| Topic | CMD | PowerShell |
|---|---|---|
| Historical origin | DOS heritage, 1981 DOS era; cmd.exe itself came with Windows NT later | Introduced 2006 |
| Commands | Built-ins, batch scripts and external executables | Cmdlets, functions, scripts, aliases and external executables |
| Aliases | DOSKEY interactive macros, not equivalent to cmdlet aliases | Built-in/custom aliases |
| Pipeline | Text streams; pipe and redirection supported | Structured .NET objects between compatible cmdlets; native output may be text |
| Output | Typically formatted text | Cmdlets typically emit objects, formatted for display |
| Scripting | .bat/.cmd; sequential and conditional chaining, loops | .ps1; functions, conditions, loops, pipelines |
| Editor | No dedicated built-in ISE | ISE for Windows PowerShell, VS Code for modern PowerShell |
| Libraries | External programs or scripts can use libraries; no native .NET object model | Native .NET integration |
| Platform | Windows | Windows PowerShell 5.1 Windows-only; modern PowerShell cross-platform |

Windows PowerShell 5.1 and PowerShell 7 differ in executable, runtime and compatibility. The ISE does not support PowerShell 7. Do not assume that PowerShell 7 is installed on every Windows target. VS Code is an existing editor option. A native executable may return text even in PowerShell; an object pipeline is not a guarantee for all commands.

## Read-only examples (illustrative, not executed)

In CMD:

```cmd
whoami
hostname
ver
dir
tasklist | findstr /i notepad
powershell.exe -NoProfile -Command "Get-Alias"
```

In PowerShell:

```powershell
$PSVersionTable
Get-Location
Get-Command dir
Get-Alias
Get-Process | Where-Object Name -eq "notepad"
Get-Process | Select-Object Name, Id, CPU
Get-Process | Get-Member
cmd.exe /c ver
```

| Syntax | Meaning |
|---|---|
| tasklist | Windows process list |
| findstr /i | Case-insensitive text search |
| pipe operator | Pass results to the next command; semantics depend on shell |
| Where-Object | Filter objects based on a property or expression |
| -eq | Equality comparison |
| Select-Object | Select objects/properties |
| Get-Member | Inspect object members |
| Get-Command | Resolve command identity, including aliases |
| -NoProfile | Skip personal profiles |
| -Command | Execute supplied PowerShell command |
| cmd.exe /c | Run the specified command and exit |

Example object properties: Name=notepad, Id=1234, CPU=0.42 seconds. Synthetic data; output varies by system, permissions and running processes. In CMD the text filter may match other strings, and if Notepad is not running either filter can return no matching process. PowerShell native executable output does not automatically become a structured process object. Use full cmdlet names in durable scripts.

Interactive shell switching: run cmd.exe from PowerShell or powershell.exe from CMD; use exit to leave the nested shell. Use pwsh.exe only if modern PowerShell is already installed.

## SSH-only training scenario

The module uses Windows hosts accessed via SSH, unlike the previous RDP-based AD lab. No assigned host, password or connection request was supplied in this section. Do not spawn or connect until a later exercise requires it.

From existing PowerShell or Ubuntu WSL2 (replace placeholder with the assigned lab IP):

```bash
ssh -V
ssh htb-student@<IP-Address>
```

The first command checks the existing SSH client. The second starts an SSH session as htb-student. The angle-bracket placeholder is not literal command input. The default TCP port is 22 unless the lab specifies otherwise. A first connection commonly prompts to verify a host key fingerprint (not necessarily a certificate); compare with a trusted value if provided and do not bypass host verification. Enter the assigned password interactively; terminal password input normally is not echoed. Never publish temporary IPs, passwords, private keys or VPN profiles. Use the Academy VPN/Pwnbox only as needed for authorized targets. On Windows OpenSSH the default shell can be CMD or another configured shell. Identify the environment before choosing syntax, check whoami and hostname, and type exit when finished.

Troubleshooting order: verify assigned host and instance status; confirm network/VPN if required; check port and client; distinguish connection timeout/refusal from host-key warning or authentication rejection. A changed host key requires verification; do not blindly delete known_hosts or turn off checks. Do not change the remote SSH configuration or firewall merely to reach a training host. No SSH connection, installation, scan or configuration change was performed.

## Professional applications

Read-only command inspection supports administration, troubleshooting, evidence gathering and later scoped security assessments. Familiarity with roles and permissions carries over from the Active Directory module. Use least privilege, document observed versus expected behavior, and keep credentials private. No project changes were made to UniTrack or ProTrack-MX.

## Original visual and interactive references

![Eight framed introductory panels](Assets/01-Windows-CLI-Introduction.svg)

- [CMD and PowerShell comparison](Guides/CLI-Shell-Comparison.md)
- [SSH connection and safety](Guides/Windows-SSH-Lab-Connection.md)
- [Read-only command reference](Tools/01-CLI-Introduction-Commands.md)
- [Three offline interactive views](Assets/01-Windows-CLI-Interactive.html) (open locally; no network calls; browser behavior not independently tested)

## Official technical references

- [CMD reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [DOSKEY macros](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey)
- [PowerShell pipelines](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipelines)
- [PowerShell aliases](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_aliases)
- [Windows PowerShell and modern PowerShell differences](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell)
- [OpenSSH overview](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_overview)
- [Windows OpenSSH configuration](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration)

## Questions and Answers

No mandatory questions or optional practical tasks appear in the supplied introductory section. Mark Complete & Next. No lab connection or installation is required at this stage.
