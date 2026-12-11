# Section 21 — Scripting and Automation Command Reference

[Lesson](../21-PowerShell-Scripting-and-Automation.md)

All examples are illustrative; run the companion lab for a complete, consistent package. The source's original local administration commands are explained for authorized use only.

| Command or syntax | Breakdown and purpose |
|---|---|
| `.\task.ps1` | Dot-backslash means current directory; execute reviewed script |
| `& $path` | Call operator executes command/path held in variable |
| `$env:PSModulePath` | Environment provider, module search list |
| `-split ';'` | Windows separator-based splitting; use PathSeparator for portability |
| `mkdir TrainingModule` | Create directory; check destination first; use New-Item for clarity |
| `New-Item -Path $path -ItemType File` | New-Item creates specified resource; File selects type |
| `ni` | Alias for New-Item |
| `Join-Path $root "TrainingModule"` | Combine parent and child safely |
| `Test-Path -LiteralPath $path` | Confirm path existence without wildcard interpretation |
| `New-ModuleManifest -Path $manifestPath -PassThru` | Write metadata file and emit its contents |
| `-RootModule 'TrainingModule.psm1'` | Bind implementation relative to manifest |
| `-ModuleVersion '1.0.0'` | Declare version |
| `-FunctionsToExport @('Get-TrainingSummary')` | Allowlist manifest functions |
| `Test-ModuleManifest -Path $manifestPath` | Validate metadata and prerequisites; not behavior |
| `Import-Module -Name $manifestPath` | Execute reviewed module initialization and expose public members |
| `Import-Module ActiveDirectory` | Load installed AD module; not an installation |
| `Get-Module` | Inspect loaded modules |
| `Get-Module -ListAvailable` | Inspect discoverable modules |
| `Get-Command -Module TrainingModule` | List exposed commands |
| `Get-Help Get-TrainingSummary -Full` | Inspect syntax, description and examples |
| `Get-Help Get-TrainingSummary -Examples` | Show examples |
| `Export-ModuleMember -Function Get-TrainingSummary` | Publish selected module function |
| `Export-ModuleMember` | Explicitly export nothing |
| `Export-ModuleMember -Variable Name` | Expose existing module variable; not function-local state |
| `Remove-Module TrainingModule` | Unload current-session module; no disk deletion |
| `$env:ComputerName` | Read local environment hostname |
| `ipconfig` | Native text network configuration |
| `Get-ADDomain` | Read authorized domain metadata; requires AD module/connectivity |
| `Get-ChildItem C:\Users\` | List profile directory entries, not confirmed logged-on users |
| `Add-Content -LiteralPath $path -Value $text` | Append text; repeated calls may duplicate |
| `Set-Content -LiteralPath $path -Value $text` | Set file content; can overwrite |
| `Get-Content -LiteralPath $path -Raw` | Read entire text as one string |
| `ConvertTo-Json -Depth 3` | Serialize nested objects within selected depth |
| `ConvertFrom-Json` | Parse serialized JSON |
| `Get-ExecutionPolicy -List` | Inspect policy scopes; do not bypass controls |

## Language tokens

| Syntax | Meaning |
|---|---|
| function Verb-Noun { ... } | Named reusable block |
| param(...) | Declare input parameters |
| [CmdletBinding()] | Advanced function behavior and common parameters |
| [ValidateSet(...)] | Allow only named values |
| [string] | Type constraint |
| $name = expression | Assignment |
| $env:name | Environment variable |
| $script:name | Nearest script/module scope |
| $global:name | Explicit global scope |
| @{} | Hashtable |
| @() | Array collection |
| [pscustomobject]@{} | Structured custom object |
| , | List/array separator |
| # / <# ... #> | Single-line / block comments |
| .SYNOPSIS / .DESCRIPTION / .PARAMETER / .EXAMPLE / .NOTES | Comment help keywords inside help block |
| try { ... } catch { ... } | Handle terminating errors |
| -ErrorAction Stop | Escalate relevant nonterminating errors |
| $_ | Current pipeline item or catch error record |

## Output and validation

Use Select-Object for data, Format-Table for display, and serialization for reports. Verify manifest, loaded version, exact exported command names, help and actual function behavior separately. Check the destination before writing and inspect the training directory before exact-path cleanup. No commands have been run for this section.

## Official references (checked December 11, 2026)

- [Modules and autoloading, Windows PowerShell 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_modules?view=powershell-5.1)
- [PSModulePath](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_psmodulepath?view=powershell-5.1)
- [Module manifests](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_module_manifests)
- [New-ModuleManifest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/new-modulemanifest?view=powershell-5.1)
- [Test-ModuleManifest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/test-modulemanifest)
- [Export-ModuleMember](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/export-modulemember)
- [Scopes](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scopes)
- [Comment-based help placement](https://learn.microsoft.com/en-us/powershell/scripting/developer/help/placing-comment-based-help-in-functions)
- [Advanced function parameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced_parameters?view=powershell-5.1)
- [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain)
- [Import-Module](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module?view=powershell-5.1)
- [Execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)
