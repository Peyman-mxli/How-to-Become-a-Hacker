# Windows baseline and update management

[Section 5](../05-Windows.md)

## Supported system and resources
Choose a supported licensed OS. Windows 10 22H2 ended standard support October 14, 2025; LTSC/ESU are distinct. The supplied lesson's old developer VM details and credentials are historical, not verified properties of the linked archive. Prefer official Windows 11 media and current requirements (supported CPU, TPM, UEFI/Secure Boot, memory and disk). Use a dedicated disposable VM disk if building a lab, never an existing physical disk. No new VM is required for the lesson. Preserve the current host.

## Optional lab A — inspect existing baseline
```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,BuildNumber
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory,HypervisorPresent
Get-PSDrive -PSProvider FileSystem | Select-Object Name,Free
$PSVersionTable
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 5 HotFixID,InstalledOn
```

CIM retrieves structured system data; Select-Object selects output properties; memory and free storage are bytes; divide by 1GB for GiB. HypervisorPresent does not prove nested support. PSVersionTable describes shell engine, not OS version. Get-HotFix reports a subset of updates, not complete compliance. Sort-Object sorts date; -First limits output. Expected actual build and resource metadata, no fixed values. No changes made; keep personal metadata private.

## PowerShell execution policy
Precedence is MachinePolicy → UserPolicy → Process → CurrentUser → LocalMachine. Machine/UserPolicy are Group Policy. Process lasts for current shell; persistent scopes have platform/version-dependent storage. Undefined means unconfigured scope. Restricted limits scripts; AllSigned requires trusted signatures; RemoteSigned distinguishes scripts originating remotely; Unrestricted permits scripts with some warnings; Bypass suppresses policy checks. None is a security boundary. Do not relax policy for routine setup.
```powershell
Get-ExecutionPolicy -List
Get-ExecutionPolicy
```

-List displays scopes; bare cmdlet reports effective policy. Source illustrates setting Unrestricted for Process; this is not adopted.

## Optional lab B — discover update module
```powershell
Get-Module -ListAvailable PSWindowsUpdate
Get-PSRepository
Find-Module -Name PSWindowsUpdate -Repository PSGallery
```

Get-Module searches available module paths; Get-PSRepository lists configured repositories; Find-Module queries package metadata and needs network access. PSWindowsUpdate is a third-party community module, not a built-in Microsoft cmdlet. Review publisher, license, version, provenance and compatibility. If needed and approved, use the gallery's reviewed installation instructions (Install-Module -Name PSWindowsUpdate -Scope CurrentUser is the ordinary PowerShellGet pattern). Import-Module loads code; do not import unknown modules. Get-Command -Module PSWindowsUpdate lists available module commands after loading a trusted module. Source's Install-WindowsUpdate -AcceptAll accepts updates and Restart-Computer -Force forces reboot; neither is executed in this lab. Prefer Windows Settings → Windows Update for normal updates. Review items and schedule reboot after saving work. Verify update history and build. Snapshot restoration may undo security updates; keep independent backups.

## Review
Why check effective policy? Precedence. Why avoid forced restart? Work interruption. Does Get-HotFix prove complete compliance? No. All examples illustrative and unexecuted.

## References
[Windows lifecycle](https://learn.microsoft.com/en-us/lifecycle/announcements/windows-10-end-of-support), [Windows 11 requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements), [Execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies), [PSWindowsUpdate](https://www.powershellgallery.com/packages/PSWindowsUpdate).
