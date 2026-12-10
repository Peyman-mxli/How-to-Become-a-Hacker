# Shell and object pipeline

## Shell, language and object model

CMD is a Windows command interpreter with batch scripting; PowerShell combines a shell, scripting language and automation framework. Windows PowerShell 5.1 uses .NET Framework and is Windows-only; separately installed open-source PowerShell 7 uses modern .NET and runs on Windows, Linux and macOS. The course comparison is useful but simplified: CMD can pipe text and launch concurrent processes; PowerShell cmdlets emit structured objects, while many external executables still emit text. Both support sequential commands; PowerShell offers jobs and runspaces, with ForEach-Object -Parallel available from version 7, not 5.1. Native batch execution is delegated to CMD rather than interpreted as PowerShell language.

| Feature | CMD | PowerShell |
|---|---|---|
| Language | Batch and command syntax | Verb-noun commands, functions and scripts |
| Pipeline | Text | Objects between cmdlets; native output may be text |
| Parallelism | Separate processes | Jobs/runspaces; version-specific parallel features |
| Extensibility | Executables and scripts | Modules, functions, .NET, native tools |

Read-only original examples:
```powershell
$PSVersionTable
Get-Process | Get-Member
Get-Process | Select-Object -First 5 Name,Id,CPU
Get-Process | Where-Object CPU -gt 10
```
CPU is cumulative processor seconds, not instantaneous percentage. The pipeline passes objects; Get-Member reveals properties and methods. Select-Object chooses properties and limits output. Where-Object filters objects by a predicate or simplified property comparison.

## Administrative and defensive relevance

Use PowerShell for server provisioning and roles, onboarding AD users, group membership and permissions, account disablement/deletion, file-share permissions, Azure VM and Microsoft Entra ID (formerly Azure AD) management, file/directory operations, system inventory, and Exchange mailbox administration on premises or in cloud environments. These require appropriate modules, authorization and sometimes services or licensing. For SOC analysts, inventory and logging support investigation; for authorized testers, understand capabilities and scope. PowerShell logging is configurable, not a guarantee every action is logged; CMD also leaves observable telemetry. Do not treat shell selection as an evasion technique. Avoid downloading and executing unknown code.

## Starting and identifying a shell

Launch Windows PowerShell through Windows Search, Windows Terminal profiles, the Windows-only Windows PowerShell ISE editor/debugger, or from CMD:
```cmd
powershell.exe
```
PowerShell 7 uses pwsh if installed. Windows Terminal hosts shells; it is not itself the interpreter. ISE is associated with Windows PowerShell 5.1, not PowerShell 7. From a nested shell, exit returns to its parent; cmd.exe opens a CMD child from PowerShell. Check $PSVersionTable before using version-dependent syntax. The usual prompt PS C:\Users\Example> indicates the shell and current location; the trailing > is not part of a command. ipconfig is a native Windows executable, not a cmdlet. Many CMD commands work via aliases/native programs, but switches and semantics can differ (e.g. where vs where.exe). The earlier practical confirmed this distinction.

## Navigation and file reading

```powershell
Get-Location
Get-ChildItem
Get-ChildItem -Path $env:USERPROFILE
Set-Location -Path $env:USERPROFILE
Set-Location -Path .\Documents
Get-Location
Get-Content -Path .\README.md
```
The first reports the current provider location; on the filesystem this is the directory. Get-ChildItem lists children: Mode contains attributes (d=directory, r=read-only, a=archive, l=reparse point in the Windows examples), LastWriteTime is modification time, Length generally gives file size in bytes, Name identifies the item. Directory length is normally blank. -Force includes hidden items where permitted, not an ACL bypass. Set-Location changes the current location; . is current, .. parent, and an absolute path starts from a drive/provider. Quoting paths with spaces avoids splitting arguments. Get-Content reads file lines; -TotalCount 5 limits first five lines; -Raw reads the file as a single string. The lesson's sample prompts/user paths are internally inconsistent; use actual Get-Location output. The sample README is illustrative, not a guaranteed file on the lab. Use Test-Path before reading or changing to example paths. No files need to be created or deleted for this lesson.

```powershell
Test-Path -Path .\README.md
Get-ChildItem -File
Get-ChildItem -Directory
Get-Location
```
These are supplemental read-only examples.

## Official references
- [Windows PowerShell vs PowerShell 7](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell)
- [Getting started](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/01-getting-started)
- [Get-Help](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-help)
- [Update-Help](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/update-help)
- [Get-Command](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command)
- [Command precedence](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_command_precedence)
- [History](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_history)
- [PSReadLine](https://learn.microsoft.com/en-us/powershell/module/psreadline/about/about_psreadline)
- [Key handlers](https://learn.microsoft.com/en-us/powershell/module/psreadline/get-psreadlinekeyhandler)
- [PSReadLine settings](https://learn.microsoft.com/en-us/powershell/module/psreadline/set-psreadlineoption)
- [PowerShell project](https://github.com/PowerShell/PowerShell)
