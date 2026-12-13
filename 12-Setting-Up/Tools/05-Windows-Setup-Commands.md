# Windows setup — command reference

[Section 5](../05-Windows.md)

| Command/token | Meaning |
|---|---|
| Get-ExecutionPolicy -List | Configured scopes |
| Get-ExecutionPolicy | Effective policy |
| Process | Session-limited scope |
| Set-ExecutionPolicy | Changes policy; source example not adopted |
| Install-Module | Install reviewed module |
| Import-Module | Load module code |
| Find-Module | Query gallery metadata |
| Install-WindowsUpdate -AcceptAll | Third-party update command; changes system; not run |
| Restart-Computer -Force | Forced restart; not run |
| -bor | Bitwise OR |
| TLS 1.2 | Transport security, not code trust |
| iex | Invoke-Expression, executes string as code; avoid download-and-run |
| choco --version | Installed CLI version |
| choco info NAME | Package metadata |
| choco source list | Configured sources |
| choco install NAME | Install reviewed package |
| choco upgrade NAME | Upgrade or install missing package |
| packages.config | XML package list |
| RefreshEnv | Chocolatey environment refresh helper |
| Write-Host | Display status text |
| allowGlobalConfirmation | Global setting, avoid enabling for training |
| Get-Command | Resolve command |
| wsl --status | WSL status |
| wsl --list --verbose | Registered distros, state and version |
| wsl --list --online | Available distro names |
| wsl -d Ubuntu -- uname -r | Run Linux kernel query in actual selected distro |
| Get-MpComputerStatus | Read Defender status |
| Add-MpPreference | Changes Defender preferences; source exclusions not adopted |
| git clone | Retrieve repository, not execute |
| Get-ChildItem / ls | PowerShell directory list |
| Set-Location / cd | Change current directory |
| Get-HotFix | Some installed update records |
| KB | Knowledge Base article identifier |
| $LASTEXITCODE | Latest native exit code |

No commands run. Consult [Microsoft PowerShell documentation](https://learn.microsoft.com/en-us/powershell/), [WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands) and [Chocolatey commands](https://docs.chocolatey.org/en-us/choco/commands/). No broad antivirus exclusions, policy weakening, automatic upgrades or forced restarts needed.
