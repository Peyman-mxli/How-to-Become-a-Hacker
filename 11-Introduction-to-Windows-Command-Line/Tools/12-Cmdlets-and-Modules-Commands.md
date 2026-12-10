# Cmdlets and modules — commands

## Cmdlets and module architecture

A compiled cmdlet is a .NET command implementing a focused operation; PowerShell functions and advanced functions can offer similar interfaces but have different CommandType values. Verb-Noun names separate intent and object, e.g. Test-WSMan. Get-Command identifies command type, Get-Help documents parameters, and piping an actual command's output to Get-Member inspects object properties and methods.

Modules package cmdlets, functions, scripts, assemblies, manifests and help/resources. A .ps1 is a script; .psm1 contains script-module code; .psd1 is a data file and can serve as a manifest; .dll may contain binary cmdlets. A manifest can identify RootModule, ModuleVersion, GUID, Author, Copyright, PowerShellVersion, compatible editions, dependencies, exported functions/cmdlets/aliases and metadata. A manifest is not proof a package is trustworthy. Imports can execute initialization code.

The course uses the archived PowerSploit/PowerView project as a historical example (course context August 2022), not a recommendation to deploy it. Its root script enumerates the module directory using $PSScriptRoot, filters containers through Where-Object (alias ?), checks the pipeline object $_ and PSIsContainer, excludes Tests/docs with -contains and negation, then iterates with ForEach-Object (alias %) and imports each selected directory. This shows composition of submodules. The source's description of -DisableNameChecking is inaccurate: it suppresses naming warnings for unapproved verbs or invalid characters; -NoClobber and -Prefix address command-name collisions. The original offensive module import and execution are not required for this exercise.

## Discover, load and inspect

```powershell
Get-Module
Get-Module -ListAvailable
Get-Module -ListAvailable -Name Microsoft.PowerShell.Utility
$env:PSModulePath -split ';'
Import-Module Microsoft.PowerShell.Utility
Get-Command -Module Microsoft.PowerShell.Utility
Get-Module Microsoft.PowerShell.Utility
```
Get-Module lists currently imported modules. -ListAvailable lists discoverable modules in PSModulePath, including already loaded ones; it is not an exhaustive search of every disk. Import-Module adds exports to the current session; use a trusted name or an inspected explicit path. Name lookup may autoload a discoverable module when its command is used. Explicit-path modules outside module search directories generally need explicit import again in new sessions. Windows PowerShell's typical search paths include user Documents/WindowsPowerShell/Modules, Program Files/WindowsPowerShell/Modules and built-in modules under Windows/System32/WindowsPowerShell/v1.0/Modules. PowerShell 7 paths differ; inspect actual values. Semicolon is the Windows separator; use [IO.Path]::PathSeparator for cross-platform handling.

ModuleType describes Script, Binary, Manifest or other types; Version, Name and ExportedCommands show identity and public command surface. Import parameters include -Name, -RequiredVersion, -MinimumVersion, -MaximumVersion, -Scope, -NoClobber, -Prefix, -Function, -Cmdlet, -Alias, -Variable, -PassThru, -Verbose and -Force. Assembly/CIM/session parameter sets differ across editions; read installed help. -Force reimports and is not a security-policy override. The source illustrates previously unavailable local-group enumeration after importing a historical module; this is conceptual, not learner evidence. Use built-in authorized inventory when suitable.

## Execution policy and trust

```powershell
Get-ExecutionPolicy
Get-ExecutionPolicy -List
```
Execution policy is an administrative safety feature, not a comprehensive security boundary. Windows scopes in precedence order: MachinePolicy, UserPolicy, Process, CurrentUser, LocalMachine. The first defined applicable scope determines the effective policy. Restricted limits script execution; AllSigned requires trusted signatures, RemoteSigned imposes signing requirements on internet-marked scripts subject to approved handling, Unrestricted permits unsigned scripts with applicable warnings, Bypass suppresses policy restrictions and warnings, Undefined removes a setting at one scope (does not mean unrestricted). If all are undefined, effective defaults differ between Windows client/server. Group Policy overrides lower scopes. The course shows an import failing with PSSecurityException and discusses policy changes; the claim that Undefined always allows scripts is false. Do not weaken policy, override Group Policy, disable endpoint protection, or use evasive workarounds. Record a policy denial and seek authorized remediation if required. No policy modification is needed for the planned exercise.

Before importing third-party code, inspect the official publisher, exact version, dependencies, manifest and scripts; use signatures/hashes when authoritative values exist. Gallery membership alone does not guarantee safety. Use least privilege, avoid suppressing confirmation, and keep a record of changes.

## Planned practical — installation and import (not yet executed)

The supplied Section 12 explicitly requests SSH to the currently assigned Academy Windows host and hands-on module installation/loading. Use WSL2 with the authorized VPN, verify the current endpoint and host identity, connect using the provided account and interactive password prompt; omit temporary IP and credential from public notes. Confirm shell/version and policy before modifying anything.

Choose Pester, a benign open-source PowerShell test framework, as a supplemental example rather than the historical offensive module. Version 5.7.1 is a known Gallery release, not a latest-version assertion. Check existing versions before deciding:
```powershell
$PSVersionTable
Get-ExecutionPolicy -List
Get-Module -ListAvailable -Name Pester
Get-Module -ListAvailable -Name PowerShellGet
Get-PSRepository
Find-Module -Name Pester -RequiredVersion 5.7.1 -Repository PSGallery
```
If an equivalent version is already installed, do not overwrite it; choose a separately justified unused benign package/version. Review publisher and exact release, dependencies and package content (Save-Module to a new dedicated directory if needed). Only after review, and if permitted:
```powershell
Install-Module -Name Pester -RequiredVersion 5.7.1 -Repository PSGallery -Scope CurrentUser
Import-Module Pester -RequiredVersion 5.7.1
Get-Module Pester | Select-Object Name,Version,Path
Get-Command -Module Pester
```
Do not use -Force or modify repository trust. If prompted for a package provider or untrusted repository, stop and review before approving. Verify installed version/path, loaded version/path and exported commands. If networking, policy or permissions block installation, document exact error without bypassing controls; consider a preapproved local package with explicit permission. After evidence, unload only the training module if appropriate and uninstall only the newly installed version if safe and authorized. No changes yet; practical acknowledgment remains pending and earned XP not confirmed.

## References
- [Modules](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_modules)
- [Get-Module](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-module)
- [Import-Module](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)
- [Get-ExecutionPolicy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-executionpolicy)
- [PowerShellGet](https://learn.microsoft.com/en-us/powershell/module/powershellget/)
- [Install-Module](https://learn.microsoft.com/en-us/powershell/module/powershellget/install-module?view=powershellget-2.x)
- [Save-Module](https://learn.microsoft.com/en-us/powershell/module/powershellget/save-module)
- [Install-PSResource](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.psresourceget/install-psresource)
- [Pester 5.7.1 package](https://www.powershellgallery.com/packages/Pester/5.7.1)
