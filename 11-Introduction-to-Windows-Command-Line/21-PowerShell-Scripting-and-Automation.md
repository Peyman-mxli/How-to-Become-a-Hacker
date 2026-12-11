# 21 — PowerShell Scripting and Automation

Module 11 | Section 21/23 | December 11, 2026

[Module index](README.md) · [Module engineering guide](Guides/PowerShell-Module-Architecture-and-Lifecycle.md) · [Functions and automation lab](Guides/PowerShell-Functions-Scope-and-Automation-Lab.md) · [Command reference](Tools/21-Scripting-and-Automation-Commands.md) · [Eight visual panels](Assets/21-Scripting-and-Automation.svg) · [Three offline learning tools](Assets/21-Scripting-and-Automation-Interactive.html)

## Why automate?

A command performs an operation once. A script collects instructions into a repeatable program. A function gives a reusable operation a name; a module packages a supported command interface, implementation and optional metadata/resources. Automation reduces repetition and makes results consistent, but incorrect automation repeats mistakes faster. Plan the input, output, permissions, error behavior and validation before writing code.

Prerequisites: basic PowerShell navigation, variables, pipelines, object properties and local file operations. The examples target Windows PowerShell 5.1 and avoid installing dependencies. PowerShell 7 differences are noted where relevant. Work only on an owned or assigned system.

## 1. Scripts versus modules

| Extension | Meaning | Typical use |
|---|---|---|
| .ps1 | PowerShell script | Execute a task or define reusable script code |
| .psm1 | Script module | Define commands, private helpers and module state |
| .psd1 | PowerShell data file | Module manifest or other structured data |

```powershell
.\task.ps1
Import-Module .\TrainingModule.psm1
```

The first line runs a reviewed script from the current directory (dot-backslash is a relative path). The second loads a module into the current PowerShell session; top-level module code runs during import. It does not simply make a file available. An explicit path is useful during development. A module can have one .psm1 or several files, including a manifest, help, nested modules, tests and other assets. Installing to a discovery path is optional.

## 2. Discovery and directory structure

```powershell
$env:PSModulePath -split [IO.Path]::PathSeparator
[Environment]::GetFolderPath("MyDocuments")
Get-Module -ListAvailable
```

The environment provider exposes process environment variables. PSModulePath contains directory search locations. Split separates the list using the platform-specific path separator (semicolon on Windows). GetFolderPath resolves the actual Documents folder, which may be redirected. Get-Module -ListAvailable finds modules in discovery locations, rather than only loaded modules. Default user directories differ between Windows PowerShell (WindowsPowerShell) and PowerShell 7 (PowerShell).

Typical package: TrainingModule/TrainingModule.psd1, TrainingModule/TrainingModule.psm1, optionally tests, help and documentation. Name consistency enables module discovery. For an isolated exercise use a new temporary directory and explicit manifest path, not a persistent profile or system-wide directory.

## 3. Module manifest

A manifest is a restricted PowerShell data file containing a hashtable. A hashtable uses @{ key = value }; an array uses @(). ModuleVersion is required for a module manifest; Gallery publishing has additional requirements. A manifest can describe metadata, required PowerShell/CLR versions, external dependencies, processing instructions, and exported members.

```powershell
New-ModuleManifest -Path '.\TrainingModule.psd1' -RootModule 'TrainingModule.psm1' -ModuleVersion '1.0.0' -FunctionsToExport @('Get-TrainingSummary') -CmdletsToExport @() -VariablesToExport @() -AliasesToExport @() -PassThru
```

New creates a file; ModuleManifest identifies the resource. Path is the destination, RootModule is the implementation relative to the manifest, ModuleVersion is the declared version, and the export lists restrict the public interface. PassThru displays the generated manifest as well as writing it. Use named exports explicitly rather than relying on version-dependent generated defaults.

Other keys: GUID identifies the module; Author, CompanyName, Copyright and Description explain provenance; RequiredModules declares dependencies; PowerShellVersion/CLRVersion declare requirements; NestedModules references additional implementations; ScriptsToProcess can run scripts during loading; TypesToProcess and FormatsToProcess configure presentation/type data; ModuleList and FileList inventory packaged resources and do not substitute for RootModule. FileList behavior has version-specific details, so do not use it as a generic execution list.

**Source clarification:** the lesson's illustrative manifest leaves RootModule commented and FunctionsToExport empty. A manifest in that state will not expose the intended function from its .psm1 simply because the file sits beside it. Set RootModule and list the intended function. Import the manifest rather than the raw .psm1 when testing the declared version and export contract.

## 4. Source scenario: local administration summary

The source proposes a quick-recon module collecting four local administration categories. The following table explains the original building blocks without publishing the source's complete reconnaissance script.

| Expression | Meaning | Caveat |
|---|---|---|
| $Hostname = $env:ComputerName | Store local computer name | Environment value is not independent identity proof |
| $IP = ipconfig | Capture native network configuration output | Typically strings, not structured network objects |
| $Domain = Get-ADDomain | Query basic Active Directory domain information | Requires available AD module, reachable domain and authorization |
| $Users = Get-ChildItem C:\Users\ | Enumerate entries in the profile directory | Not proof of interactive logons; folders may be stale/default/shared |
| New-Item path -ItemType File | Create output file | Existing target can produce an error |
| $Vars = "label", $value, ... | Compose a sequence using comma-separated elements | Mixed objects may stringify poorly |
| Add-Content path $Vars | Append content to a file | Repeated execution can append duplicate data; choose intentional write behavior |

Import-Module ActiveDirectory loads a dependency if available. Do not install RSAT or query directory services without authorization. An unconditional import can prevent unrelated functions from loading when the dependency is absent; optional features can check prerequisites separately. For structured local inventory prefer appropriate object-producing cmdlets, and select the properties needed rather than formatting before export. For reporting, choose ConvertTo-Json, Export-Csv or explicit Out-String according to the audience and data shape. Do not publish host inventory, real user details, or credentials.

The original writes recon.txt under the Desktop; Desktop can be redirected or unavailable in remote sessions. Resolve known folders rather than assuming a fixed home path, or request a dedicated output path. Creating a file and then appending is not the same as atomically replacing a report. Test the output destination and avoid overwriting unrelated files.

## 5. Functions, variables and comments

```powershell
function Get-TrainingMessage {
    # Store a benign training label.
    $message = "Module training ready"
    $message
}
```

Function defines a named command; braces delimit its body. The name follows Verb-Noun naming. Assignment stores a value; an expression on the success output stream returns it to the caller. Defining a function does not execute its body. In PowerShell, unassigned success output also flows to the caller, so suppress incidental output deliberately when it is not part of the interface.

A # starts a line comment; <# and #> delimit a block comment. Comments should explain intent, constraints and nonobvious decisions rather than repeat syntax. Comment-based help uses recognized keywords to describe purpose, parameters and examples. It can be inside the function at the beginning/end or immediately preceding it in a script module (at most one blank line before the definition).

```powershell
function Get-TrainingMessage {
    <#
    .SYNOPSIS
    Returns a fixed training message.
    .DESCRIPTION
    Demonstrates a reusable function without side effects.
    .EXAMPLE
    Get-TrainingMessage
    .NOTES
    No network access or file writes.
    #>
    "Module training ready"
}
```

Use Get-Help Get-TrainingMessage -Full or -Examples to check what the user sees.

## 6. Exports and scope

```powershell
Export-ModuleMember -Function Get-TrainingMessage
```

Export-ModuleMember defines the public interface of a script module. Without explicit exports, functions and aliases are normally exposed by a script module, but variables are not. An empty invocation exports no members; a manifest can further restrict exports. Use an explicit allowlist. Export is encapsulation, not an operating-system security boundary.

Global is the root of a session's ordinary scope hierarchy; local is the current scope; script refers to the nearest script scope (or global when none). Functions commonly create child scopes. Modules have their own session state rather than merely being child scopes of their importer. $script:name refers to the module/script scope from inside its function. $global:name is explicit global state. Private visibility and scope modifiers are not permissions.

The source tries to export Hostname while assigning it inside Get-Recon. A variable created only in a function's local scope does not automatically become an exportable module variable. Prefer returning the object to the caller instead of publishing mutable variables. If state is needed, define it deliberately in module scope and document its lifecycle.

## 7. Validation and use

```powershell
Test-ModuleManifest .\TrainingModule.psd1
Import-Module .\TrainingModule.psd1 -ErrorAction Stop
Get-Module TrainingModule | Select-Object Name,Version,ModuleType
Get-Command -Module TrainingModule
Get-Help Get-TrainingMessage -Full
Remove-Module TrainingModule
```

Use a manifest with the correct names for the functions actually implemented. Test-ModuleManifest checks manifest structure, dependencies and declared file paths; it does not prove behavior. Import-Module loads reviewed code; Get-Module shows loaded module metadata; Get-Command lists exposed commands; Get-Help checks discoverability; Remove-Module unloads module members from the current session, not files from disk. Use the exact lab in the companion guide for a consistent complete package.

The source shows a direct .psm1 import reporting version 0.0, which is not evidence the manifest version 1.0 was used. Its displayed import path and quotation are inconsistent with the earlier directory. Construct paths with Join-Path, import the .psd1 and inspect the actual result. The source's sample help and directory output demonstrate help/creation, not independent validation of every report field.

## 8. Professional automation

Use explicit input validation, narrow privileges, typed outputs, error handling (try/catch with -ErrorAction Stop for relevant nonterminating errors), repeatable operations and tests. Keep destructive or state-changing actions separate and explicitly authorized; use ShouldProcess where appropriate. Review module code before import, including dependencies and top-level statements. Never relax execution policy or application controls just to make an exercise run. Keep secrets out of scripts and logs.

## HTB questions and practical

No mandatory question, answer field or practical acknowledgment appears in the supplied section. A target is shown and a worked module example is included, but no explicit graded lab requirement. Optional training is documented in GitHub only under the learner's new workflow. No learner execution, imports, file creation, AD query or runtime validation for Section 21 has been observed. Next: Mark Complete & Next and provide actual Section 22/23.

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
