# PowerShell Module Architecture and Lifecycle

[Section 21](../21-PowerShell-Scripting-and-Automation.md)

## Learning goals and mental model

A module is a package with an implementation and a public contract. A script is an execution entry point. A manifest is configuration, not the implementation itself. Think of the module as a library: callers depend on its public command names and output schema, not internal helper functions.

### Module discovery

```powershell
$PSVersionTable | Select-Object PSVersion,PSEdition
$env:PSModulePath -split [IO.Path]::PathSeparator
Get-Module -ListAvailable | Select-Object Name,Version,Path
```

PSVersion and PSEdition identify the running engine; pipe transfers objects to Select-Object; -ListAvailable searches discovery paths. A module can exist on disk without being loaded. Importing by explicit path avoids ambiguity in development. Autoloading is convenient but depends on discoverability and session settings. The current-user Windows PowerShell directory normally uses WindowsPowerShell under Documents; PowerShell 7 uses PowerShell. Inspect actual paths instead of guessing, particularly with redirected folders. AllUsers paths may need elevation; this exercise uses neither.

### Manifest anatomy and compatibility

| Key | Why it exists | Typical example |
|---|---|---|
| RootModule | Bind implementation | TrainingModule.psm1 |
| ModuleVersion | Identify release | 1.0.0 |
| GUID | Stable package identity | Generate once with [guid]::NewGuid() |
| Author / Description | Provenance and purpose | Training project / Local reporting |
| PowerShellVersion | Minimum engine | 5.1 |
| RequiredModules | External dependencies | Empty for this exercise |
| NestedModules | Supporting modules | Relative module paths |
| ScriptsToProcess | Import-time scripts | Avoid unnecessary side effects |
| TypesToProcess / FormatsToProcess | Type/format metadata | Optional approved files |
| FunctionsToExport / AliasesToExport | Public commands | Explicit names |
| CmdletsToExport / VariablesToExport | Other public members | Empty unless necessary |
| ModuleList / FileList | Packaged inventory | Optional lists |

A hashtable is not JSON; it uses assignment and PowerShell literal syntax. The manifest's RootModule is relative to its directory in normal portable packages. Export restrictions are applied to what the implementation exports. Set both lists explicitly; do not rely on generated wildcard defaults. ModuleVersion and GUID are metadata, not signatures or proof of trust.

## Optional Lab A — Build a self-contained module

**Prerequisites:** local Windows PowerShell 5.1 or PowerShell 7, ordinary user privileges, a new directory under TEMP, execution permitted by existing policy. No network, external dependency, AD query or installation. All outputs below are expected, not observed.

### Step 1 — Reserve a unique workspace

```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("HTB-S21-" + [guid]::NewGuid().ToString("N"))
$moduleDir = Join-Path $root "TrainingModule"
Test-Path -LiteralPath $root
```

Join-Path combines path segments; GetTempPath resolves temporary storage; NewGuid produces a unique identifier; ToString("N") removes GUID separators; plus joins strings. Expected False. If True, stop and select another workspace. Do not reuse or remove an existing directory.

```powershell
New-Item -ItemType Directory -Path $moduleDir -ErrorAction Stop
$codePath = Join-Path $moduleDir "TrainingModule.psm1"
$manifestPath = Join-Path $moduleDir "TrainingModule.psd1"
```

New-Item creates the directory including needed parent; -ItemType Directory requests a folder; -ErrorAction Stop stops on an error. Inspect FullName and verify it matches the newly selected directory.

### Step 2 — Write the implementation

```powershell
@'
function Get-TrainingLabel {
    "Training"
}

function Get-TrainingSummary {
    <#
    .SYNOPSIS
    Produces an original benign training object.
    .PARAMETER Name
    A nonempty label for the exercise.
    .EXAMPLE
    Get-TrainingSummary -Name Demo
    #>
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)]
        [ValidateNotNullOrEmpty()]
        [string]$Name
    )
    [pscustomobject]@{
        Name = $Name
        Category = Get-TrainingLabel
        Status = 'Ready'
    }
}

Export-ModuleMember -Function Get-TrainingSummary
'@ | Set-Content -LiteralPath $codePath -Encoding UTF8
```

The single-quoted here-string preserves source text and prevents expansion of $Name in the authoring shell. Its delimiters must be on the correct lines. Set-Content writes text to the file; -LiteralPath treats the path literally; -Encoding UTF8 selects a portable text encoding (BOM behavior differs by edition). The private helper emits a fixed string; the public function returns a typed custom object. [CmdletBinding()] adds advanced-function behavior including common parameters; param declares inputs; Mandatory requires Name; ValidateNotNullOrEmpty rejects null/empty values; [string] constrains the parameter type. No host identifiers or network data are collected.

### Step 3 — Create and inspect the manifest

```powershell
New-ModuleManifest -Path $manifestPath -RootModule 'TrainingModule.psm1' -ModuleVersion '1.0.0' -PowerShellVersion '5.1' -Author 'Training' -Description 'Offline module exercise' -FunctionsToExport @('Get-TrainingSummary') -CmdletsToExport @() -VariablesToExport @() -AliasesToExport @() -PassThru
Test-ModuleManifest -Path $manifestPath | Select-Object Name,Version,ModuleType
```

Expected Name TrainingModule, Version 1.0.0, module type Script (inspect actual environment). PassThru prints generated content while writing it. Test verifies declared files and manifest requirements; no assertion of functional correctness yet. Review code before import, even after manifest validation.

### Step 4 — Import and prove the public API

```powershell
Import-Module -Name $manifestPath -ErrorAction Stop
Get-Module TrainingModule | Select-Object Name,Version,Path
Get-Command -Module TrainingModule | Select-Object Name,CommandType
Get-Help Get-TrainingSummary -Full
Get-TrainingSummary -Name Demo
```

Expected public function Get-TrainingSummary; no Get-TrainingLabel export. Expected object:

```text
Name Category Status
---- -------- ------
Demo Training Ready
```

Name is the input; Category comes from the private helper; Status is a fixed training value. This is output from a function call, not from module import. Check the exact properties:

```powershell
$result = Get-TrainingSummary -Name Demo
$result.Name -eq "Demo"
$result.Category -eq "Training"
$result.Status -eq "Ready"
```

Expected True three times. Equality checks compare the values rather than merely checking the module loaded. If the public command collides with an existing command, inspect Get-Command -All and use the module-qualified name TrainingModule\Get-TrainingSummary.

### Step 5 — Negative tests and cleanup

```powershell
try { Get-TrainingSummary -Name "" -ErrorAction Stop } catch { $_.Exception.Message }
Remove-Module -Name TrainingModule -ErrorAction Stop
Get-Module TrainingModule
Get-ChildItem -LiteralPath $moduleDir -Force
```

Expected validation failure for empty input; no module listed after unloading; exactly two expected files remain. Only if the inventory matches the training files, remove them by exact path:

```powershell
Remove-Item -LiteralPath $codePath,$manifestPath -ErrorAction Stop
Remove-Item -LiteralPath $moduleDir -ErrorAction Stop
Remove-Item -LiteralPath $root -ErrorAction Stop
Test-Path -LiteralPath $root
```

Expected False. If unexpected files appear, stop and inspect rather than recursively deleting. Remove-Module is not uninstallation; deleting files does not automatically unload commands from an active session.

## Troubleshooting matrix

| Symptom | Likely cause | Diagnostic / remedy |
|---|---|---|
| Module not found | Wrong path or discovery path | Test-Path; check PSModulePath; use exact manifest path |
| Import blocked | Execution policy or organizational control | Get-ExecutionPolicy -List; follow administrator-approved process; do not bypass |
| Version 0.0 | Raw script module imported instead of manifest | Import reviewed .psd1 and inspect version |
| No exported function | Empty export list, wrong RootModule or typo | Test-ModuleManifest; inspect both export allowlists |
| Helper unexpectedly public | Missing explicit exports | Restrict module and manifest to intended commands |
| Missing dependency | Required module absent or incompatible | Get-Module -ListAvailable; consult dependency requirements |
| Stale implementation | Existing loaded module | Remove-Module then import reviewed version; avoid unloading unrelated modules |
| Help missing | Keyword/placement incorrect | Put help at beginning of function; Get-Help -Full |

## Review with answers

1. Why use a manifest? It makes version, dependencies and public surface explicit; code is in the implementation.
2. Why import by path? It selects a specific development copy without permanently changing discovery paths.
3. Does manifest validation prove correct output? No; execute behavioral tests.
4. Does Remove-Module delete disk files? No; it unloads session state.
5. Why use a unique temporary root? It avoids collisions and makes safe cleanup possible.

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
