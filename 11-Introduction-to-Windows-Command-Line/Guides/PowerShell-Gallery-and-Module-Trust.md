# Gallery and module trust

## Execution policy and trust

```powershell
Get-ExecutionPolicy
Get-ExecutionPolicy -List
```
Execution policy is an administrative safety feature, not a comprehensive security boundary. Windows scopes in precedence order: MachinePolicy, UserPolicy, Process, CurrentUser, LocalMachine. The first defined applicable scope determines the effective policy. Restricted limits script execution; AllSigned requires trusted signatures, RemoteSigned imposes signing requirements on internet-marked scripts subject to approved handling, Unrestricted permits unsigned scripts with applicable warnings, Bypass suppresses policy restrictions and warnings, Undefined removes a setting at one scope (does not mean unrestricted). If all are undefined, effective defaults differ between Windows client/server. Group Policy overrides lower scopes. The course shows an import failing with PSSecurityException and discusses policy changes; the claim that Undefined always allows scripts is false. Do not weaken policy, override Group Policy, disable endpoint protection, or use evasive workarounds. Record a policy denial and seek authorized remediation if required. No policy modification is needed for the planned exercise.

Before importing third-party code, inspect the official publisher, exact version, dependencies, manifest and scripts; use signatures/hashes when authoritative values exist. Gallery membership alone does not guarantee safety. Use least privilege, avoid suppressing confirmation, and keep a record of changes.

## PowerShell Gallery and package lifecycle

PowerShellGet is the course's package-management module. Its commands include Find-Command, Find-DscResource, Find-Module, Find-RoleCapability, Find-Script; Get-InstalledModule/Script and Get-PSRepository; Install-Module/Script, Save-Module/Script, Update-Module/Script and Uninstall-Module/Script; Register/Set/Unregister-PSRepository; Publish-Module/Script; New/Test/Update-ScriptFileInfo and Update-ModuleManifest. Availability depends on version. Modern PSResourceGet offers Find-PSResource, Install-PSResource and related commands; it does not change the lesson's expected answer.

```powershell
Get-Command -Module PowerShellGet
Get-PSRepository
Find-Module -Name Pester -RequiredVersion 5.7.1 -Repository PSGallery
```
The original source uses AdminToolbox and a historical 11.0.8 result; that is not a current-version claim. Find-Module queries a registered repository. Install-Module downloads and installs packages; -Scope CurrentUser can avoid elevation. The course's blanket administrator requirement is inaccurate. Save-Module downloads for inspection without installing. Installed and imported are distinct states; module autoloading may occur on first use if discoverable. GitHub can host module source, but inspect a pinned release and provenance first, rather than executing remote content. Git/GitHub workflow is deferred by the course. Avoid global repository trust changes and force/allow-clobber unless explicitly justified.

## Named tools in the lesson

AdminToolbox: collection of IT administration tools (AD, Exchange, network, files, storage, virtualization). ActiveDirectory: Microsoft RSAT/AD module for authorized users, groups and directory administration. Empire/Situational Awareness: framework components for security assessments, discussed at a capability level. Inveigh: network spoofing/interception risk and defensive awareness. BloodHound/SharpHound: graph-based AD relationship and attack-path analysis, with sensitive collection and data handling considerations. PowerSploit/PowerView: historical assessment tooling and module architecture example. No offensive tools are installed, executed or used as the practical payload; no attack procedure is reproduced.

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
