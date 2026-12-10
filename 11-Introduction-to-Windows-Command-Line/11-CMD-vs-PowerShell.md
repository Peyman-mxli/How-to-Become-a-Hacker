# 11 — CMD vs. PowerShell

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](10-Working-With-Scheduled-Tasks.md)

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

## Help and discovery

```powershell
Get-Help Test-WSMan
Get-Help Test-WSMan -Examples
Get-Help Test-WSMan -Detailed
Get-Help Test-WSMan -Full
Get-Help Test-WSMan -Online
Get-Command Test-WSMan -Syntax
```
Get-Help describes syntax, parameter sets, synopsis, examples, related links and remarks when installed. Square brackets indicate optional elements; angle brackets describe value types; braces list permitted alternatives in the supplied syntax. Test-WSMan sends a WS-Management identification request; the lesson's sample shows ComputerName, ApplicationName, Authentication (None, Default, Digest, Negotiate, Basic, Kerberos, ClientCertificate, Credssp), CertificateThumbprint, Credential, Port, UseSSL and common parameters. Its response can identify schema, protocol and product when the service responds. Reading help does not contact a target. Running Test-WSMan does; only test permitted endpoints.

Update-Help downloads help for supported installed modules, requires connectivity, may require elevation for protected module directories, and some modules have no downloadable help. It does not upgrade PowerShell itself. The source shows partial help before the update and synopsis/description/related links after. No help update was executed for this section. -Online opens a browser when available; -Examples, -Detailed and -Full offer different levels of detail.

```powershell
Get-Command
Get-Command -Verb Get
Get-Command -Name 'Get-*'
Get-Command -Noun 'Windows*'
Get-Command Get-ChildItem -Syntax
Get-Command where -All
```
Get-Command discovers commands, including available module commands where applicable; no argument lists discoverable cmdlets, functions and aliases, not simply already-loaded commands. Verb-noun convention describes intent and subject. -Verb and -Noun target those parts; -Name supports wildcards over the whole name. Windows* matches a noun beginning with Windows, not any internal substring. Output includes CommandType, Name, Version and Source. Results depend on edition and installed modules. Discover with Get-Command; learn usage with Get-Help.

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

## Session history, PSReadLine and keyboard editing

PowerShell engine history is session-scoped; Get-History exposes IDs and command lines. $MaximumHistoryCount defaults to 4096 in modern Windows PowerShell and PowerShell. PSReadLine is a separate interactive editing module with its own history limit and save mode. Its default Windows history file is under $env:APPDATA\Microsoft\Windows\PowerShell\PSReadLine, named for the host (often ConsoleHost_history.txt), typically per user/host rather than all users across a machine. Use the actual configured path rather than assuming it.

```powershell
Get-History
$MaximumHistoryCount
Get-Module PSReadLine
Get-PSReadLineOption | Select-Object HistorySavePath,HistorySaveStyle,MaximumHistoryCount
Get-PSReadLineKeyHandler
```
Get-History returns the current session records. Invoke-History -Id n (alias r where present) executes the historical command again, so inspect its meaning and side effects before invoking. The course's sample ID 14 is illustrative, not a universal command number. History can contain confidential data; review only your own authorized history, and do not publish its contents. PSReadLine attempts to avoid saving sensitive entries (course mentions password, asplaintext, token, apikey, secret); filtering is version-dependent and imperfect, not a credential protection guarantee. Session history has no equivalent reliable filtering. The sample contains a remote execution/download command; it is not needed for study and is not reproduced. Do not clear history or change logging to conceal activity.

Clear-Host (clear/cls) clears the visible host display without deleting variables or history. Ctrl+R searches previous entries; Ctrl+L clears screen where bound; Up/Down navigate history; Escape reverts edits, normally clearing newly typed input, but a history-recalled line can revert to its original content. The source lists Ctrl+Alt+Shift+? as shortcut help and F7 as interactive history; these depend on console, PSReadLine version, mode and bindings, not universal defaults. Use Get-PSReadLineKeyHandler to verify. Tab and Shift+Tab cycle completions in many Windows bindings; behavior can differ by edit mode. No shortcut was tested in the live shell for this section.

## Aliases and command resolution

```powershell
Get-Alias
Get-Alias -Name dir,cd,cat
Get-Command gh -All
Set-Alias -Name TrainingHelp -Value Get-Help
Get-Alias -Name TrainingHelp
```
Set-Alias creates or changes a name in the current scope/session; -Name sets alias, -Value the target. Check name conflicts first. The course uses gh; that could shadow GitHub CLI, so choose a unique example. Aliases do not embed arguments. Do not replace existing aliases unintentionally. Use full names in scripts for clarity. Default aliases vary by edition/platform. Common Windows examples: pwd/gl → Get-Location; ls/dir/gci → Get-ChildItem; cd/sl/chdir → Set-Location; cat/type/gc → Get-Content; clear/cls → Clear-Host; fl/ft → Format-List/Format-Table; gal → Get-Alias; man → help where available; % → ForEach-Object; ? → Where-Object; cp/copy → Copy-Item; del → Remove-Item; compare/diff → Compare-Object. Windows PowerShell 5.1 may map curl and wget to Invoke-WebRequest; PowerShell 7 defaults differ. curl.exe explicitly selects the native binary when available. Alias, function, cmdlet, external executable is the normal unqualified precedence. Get-Command -All helps diagnose ambiguity. Format commands are intended for final presentation, not preserving original objects for later processing.

## Assessment and practice

Three mandatory conceptual questions, each worth 30 available XP, addressed privately from the supplied lesson (help lookup, current location, and clearing typed input). Exact responses omitted from public notes. No mandatory practical task in this section. The supplied interface shows advancement to Section 11, but previous platform acceptance and XP are not independently confirmed. Examples are for local or assigned authorized lab use; no new live commands, installation, help update, alias changes or history inspection performed. Source demonstrations and supplemental examples are not test results.

## Learning aids

![Eight original visual panels](Assets/11-CMD-vs-PowerShell.svg)

- [Shell and object pipeline](Guides/PowerShell-Shell-and-Object-Pipeline.md)
- [Help, history and aliases](Guides/PowerShell-Help-History-and-Aliases.md)
- [Command reference](Tools/11-PowerShell-Basics-Commands.md)
- [Three offline interactive learning views](Assets/11-PowerShell-Basics-Interactive.html) — illustrative, browser runtime not tested.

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
