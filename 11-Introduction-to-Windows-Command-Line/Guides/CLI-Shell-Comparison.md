# CMD and PowerShell comparison

[Introduction](../01-Introduction.md)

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

Windows PowerShell 5.1 and modern PowerShell are different editions; check the version instead of assuming compatibility. CMD can pipe text and use DOSKEY macros; PowerShell aliases resolve commands and do not themselves represent arbitrary argument strings. CMD syntax and PowerShell syntax are not interchangeable even for familiar aliases such as dir. Sequential commands and scripts are supported by both. Native programs can output text, and formatting is distinct from objects.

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

## References
- [CMD reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [DOSKEY macros](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey)
- [PowerShell pipelines](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipelines)
- [PowerShell aliases](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_aliases)
- [Windows PowerShell and modern PowerShell differences](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell)
- [OpenSSH overview](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_overview)
- [Windows OpenSSH configuration](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration)
