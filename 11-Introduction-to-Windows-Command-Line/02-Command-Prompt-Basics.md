# 02 — Command Prompt Basics

December 2, 2026 | Independent study notes

[Module index](README.md) · [Previous section](01-Introduction.md) · [Official course](https://academy.hackthebox.com/course/preview/introduction-to-windows-command-line)

## CMD fundamentals

CMD is the Windows command interpreter with DOS COMMAND.COM heritage. It executes built-ins, scripts and external programs. Command-line administration can reduce graphical overhead, although resource consumption depends on the operation. The lesson describes a security assessment where PowerShell was restricted but CMD remained available. Defensive application control needs to address the broader executable surface and actual permissions.

Access CMD by Windows+R, enter cmd; by searching Start; by opening the installed executable; or by launching cmd.exe from PowerShell. The usual native Windows executable location is C:\Windows\System32\cmd.exe. Windows may be installed on another drive and filesystem redirection can matter for 32-bit processes on 64-bit Windows. Use environment and path inspection to validate. A normal shell is not an elevated shell.

## Access and authorization

Local access uses physical peripherals or a VM console; networking is not inherently required. Remote access requires a route, configured service, authentication and authorization. A remote session is not necessarily a graphical desktop. CMD inherits the caller's security context; launching it is not privilege elevation.

| Technology | Common port | Administrative purpose |
|---|---|---|
| Telnet | TCP 23 | Legacy text access, normally unencrypted; avoid for administration. |
| SSH | TCP 22 | Encrypted remote terminal. |
| PsExec | SMB TCP 445 commonly | Authorized remote process execution; permissions and service access matter. |
| WinRM | TCP 5985 HTTP / 5986 HTTPS | WS-Management remote administration. |
| RDP | TCP/UDP 3389 commonly | Remote graphical session. |
| Other protocols | Varies | Depends on tool and configured service. |

Ports are illustrative defaults, not proof that services are enabled. Restrict management reachability, use least privilege, strong authentication, appropriate encryption and logging. Avoid enabling unused protocols or weakening application control. A restriction on PowerShell alone does not cover all executable paths.

The course scenario is a system administrator deciding how to support headquarters and remote branch users: consider physical proximity, remote reachability, user activity, task, impact and permission.

## Reading the prompt and directory output

```text
C:\Users\Learner\Desktop> dir
 Volume in drive C has no label.
 Directory of C:\Users\Learner\Desktop
12/02/2026  09:00 AM    <DIR>          .
12/02/2026  09:00 AM    <DIR>          ..
12/02/2026  09:00 AM    <DIR>          Notes
12/02/2026  09:00 AM                 0 example.txt
12/02/2026  09:00 AM             2,391 shortcut.lnk
               2 File(s)          2,391 bytes
               3 Dir(s)  35,102,117,888 bytes free
```

Synthetic example; not a lab transcript. Prompt shows working directory, > separates it from typed input, dir requests listing. Volume label and serial identify volume; directory header identifies requested path; date and time describe entry metadata, normally last write time in default DIR; <DIR> marks a directory, number marks file size in bytes; dot is current directory and double dot parent. Summary reports files, aggregate file bytes, directory count (including displayed dot entries here), and volume free bytes. A zero-byte file exists but contains no file data. .lnk is a shortcut, not necessarily the target file itself. Course example had six files, two dot entries, 2,391 bytes total and 35,102,117,888 bytes free. The only nonzero-sized listed file accounted for the total. Standard dir may omit hidden/system entries; listing is not proof of complete visibility.

## Optional read-only CMD reference

Run on your own computer or assigned authorized Windows host, not on arbitrary systems.

```cmd
where cmd.exe
echo %ComSpec%
echo %SystemRoot%
dir "%SystemRoot%\System32\cmd.exe"
cd
dir
dir /a
dir /b
dir /w
dir /p
dir /o:n
cd ..
whoami
hostname
ver
```

| Command/parameter | Interpretation |
|---|---|
| where cmd.exe | Find matching executable paths in current directory and PATH. Multiple matches can exist. |
| %ComSpec% | Conventional command interpreter environment variable, not immutable evidence. |
| %SystemRoot% | Windows installation directory; often C:\Windows. |
| cd | Show current directory in CMD without arguments. |
| dir | List directory entries and summary. |
| /a | Include entries according to attributes; without a specific attribute includes hidden/system entries. |
| /b | Bare listing. |
| /w | Wide listing. |
| /p | Pause after each screen. |
| /o:n | Sort by name. |
| cd .. | Navigate to parent directory. |
| whoami / hostname / ver | Report current identity, hostname and Windows version. |

PowerShell resolves "where" as an alias in common installations, so use where.exe cmd.exe there. $env:ComSpec and $env:SystemRoot are the corresponding PowerShell environment-variable expressions. To use actual CMD semantics for listing from PowerShell, invoke cmd.exe /c dir. All outputs are illustrative; these commands were not executed for this lesson.

## Recovery environment case study: security implications

The supplied lesson describes historical Windows 7 offline tampering with a pre-logon accessibility executable (Sticky Keys, sethc.exe) to obtain a privileged command interpreter. The key issue is that a trusted login-screen component may run under SYSTEM before normal interactive authentication. If an attacker can modify operating-system files offline, login password checks alone cannot guarantee system integrity. This is a historical scenario, not an instruction to reproduce a login bypass, not a claim that Windows 11 is vulnerable, and not an exercise executed in this lesson.

WinRE is a legitimate recovery environment for repairing boot and operating-system issues. Authorized administrators should use documented recovery procedures; protect storage with BitLocker, protect recovery keys, restrict physical access and boot configuration, maintain supported patched systems, use Secure Boot where applicable (not a substitute for encryption), monitor accessibility-binary integrity and unusual pre-logon processes, and investigate suspected tampering through approved incident response. No replacement, privilege escalation, authentication bypass, or recovery configuration change was attempted.

## Assigned exercise status

A Windows 11 SSH target and one 30-XP question were supplied. The expected response was located directly in the supplied lesson and provided privately. No SSH session was established, no commands were executed and no answer acceptance or XP was verified. Public notes contain generic command knowledge rather than a copied assessment prompt/solution; access-tier publication eligibility remains unverified. Assigned credentials and temporary addresses are excluded.

## Visual and interactive references

![Eight original framed panels](Assets/02-CMD-Basics.svg)

- [Local and remote access](Guides/CLI-Local-and-Remote-Access.md)
- [Recovery integrity](Guides/Windows-Recovery-and-Integrity.md)
- [CMD inspection reference](Tools/02-CMD-Basic-Commands.md)
- [Three offline interactive views](Assets/02-CMD-Basics-Interactive.html) — open locally; browser behavior not independently tested.

## Official references

- [CMD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [DIR](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [CD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [WHERE](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/where)
- [Windows remote management](https://learn.microsoft.com/en-us/windows/desktop/winrm/installation-and-configuration-for-windows-remote-management)
- [PowerShell SSH remoting](https://learn.microsoft.com/en-us/powershell/scripting/learn/remoting/ssh-remoting-in-powershell-core)
- [Windows Recovery Environment](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-recovery-environment--windows-re--technical-reference)
- [BitLocker recovery](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-recovery-guide-plan)

## Questions and Answers

One mandatory question (+30 displayed XP); source-supported response supplied privately, acceptance pending. Independent review: explain how where.exe, ComSpec, and SystemRoot help identify the interpreter and why directory listing is not proof of elevation. No other mandatory exercise was supplied.
