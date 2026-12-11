# PowerShell Functions, Scope and Automation

[Section 21](../21-PowerShell-Scripting-and-Automation.md)

## Fundamentals: values, state and execution

A variable stores an object reference or value. PowerShell variables need no declared type unless you choose one; assigning a command captures its success output. A function packages steps and can return objects. Braces form a script block. Parentheses group expressions; brackets denote type literals/attributes or indexing. Commas form lists; @{ } forms a hashtable; @() collects an array. The pipeline transfers objects between commands; native command output often arrives as text. Errors and verbose messages are separate streams, and formatting commands produce presentation objects rather than ordinary data records.

```powershell
function Get-TrainingResult {
    param([string]$Label = "Demo")
    [pscustomobject]@{ Label = $Label; Status = "Ready" }
}
Get-TrainingResult -Label "First" | Select-Object Label,Status
```

Define function name and body; param declares Label with a default; [string] specifies type; [pscustomobject] turns keyed fields into an object; Select-Object projects fields. Expected: Label First, Status Ready. The named command can be called repeatedly without copying its implementation.

## Scope — understand before modifying variables

| Scope | Meaning | Practical consequence |
|---|---|---|
| Global | Root session scope | Shared global names may collide |
| Local | Current execution scope | Function-local assignment ordinarily stays local |
| Script | Nearest script scope; module state inside module | Useful for deliberate internal configuration |
| Child | Scope created for a function or invoked script | Can read visible parent values; changes need explicit scope if intended |
| Private visibility | Item visible only in its defining scope | Encapsulation, not a security boundary |

Modules maintain session state distinct from the caller. Dot-sourcing (dot followed by space and a script path) runs a script in the current scope; calling with .\name.ps1 normally creates script scope. Dot-backslash and dot-sourcing are not the same. Use the call operator & with quoted paths when necessary. Avoid unnecessary global state, and do not dot-source unreviewed code.

### Optional Lab B — Observe local scope

Run in a fresh local training session. All expected outputs are illustrative. No file, network or privileged operations.

```powershell
$trainingLabel = "Parent"
function Get-TrainingScope {
    $trainingLabel = "Child"
    $trainingLabel
}
Get-TrainingScope
$trainingLabel
```

Expected Child then Parent. The first is emitted by the function, the second by its caller. The function's local assignment did not overwrite the caller variable. Remove the isolated definitions when finished: Remove-Item -LiteralPath Function:\Get-TrainingScope; Remove-Variable -Name trainingLabel (only names created in a fresh training session).

### Comment-based help

```powershell
function Get-TrainingLevel {
    <#
    .SYNOPSIS
    Returns an approved training level.
    .DESCRIPTION
    Shows parameter validation and output objects.
    .PARAMETER Level
    The learning level to display.
    .EXAMPLE
    Get-TrainingLevel -Level Basic
    .NOTES
    Illustrative only.
    #>
    [CmdletBinding()]
    param(
        [ValidateSet("Basic","Advanced")]
        [string]$Level = "Basic"
    )
    [pscustomobject]@{ Level = $Level; Status = "Ready" }
}
Get-Help Get-TrainingLevel -Examples
Get-TrainingLevel -Level Advanced
```

.SYNOPSIS summarizes; .DESCRIPTION explains behavior; .PARAMETER names an argument; .EXAMPLE shows real usage; .NOTES provides context. ValidateSet rejects values outside the list and supports completion. [CmdletBinding()] supplies common parameters. Expected Advanced / Ready. Calling with -Level Unknown should fail validation before the function body runs. Use a fresh session or remove the training function after completion.

## Source scenario — design review, not a copied operational script

The supplied example combines computer name, ipconfig, Get-ADDomain and C:\Users listing into a single text report. These are different data types and have different prerequisites. ComputerName is environment state; ipconfig is native textual output; Get-ADDomain returns AD data but needs an available AD module and reachable authorized domain; profile-directory entries are not proof of interactive logon. An administrator should use the minimal necessary data, handle unavailable dependencies independently, and retain structured fields. Use object output rather than mixing raw objects into an untyped text array. Source uses New-Item followed by Add-Content; repeat runs can append. Use a unique destination or explicit overwrite agreement. No AD operation is required in this supplemental practice.

## Optional Lab C — Produce a repeatable offline report

Goal: use synthetic data to learn parameterization, loops, error handling, JSON and file verification. No live host or user inventory. Run in fresh local PowerShell with existing policy. Expected output only.

```powershell
function Get-TrainingReport {
    [CmdletBinding()]
    param(
        [ValidateSet("Network","Services","Storage")]
        [string]$Category = "Network"
    )
    $items = @("Check-1","Check-2")
    foreach ($item in $items) {
        [pscustomobject]@{
            Category = $Category
            Check = $item
            Result = "Illustrative"
        }
    }
}
$report = @(Get-TrainingReport -Category Services)
$report | Format-Table -AutoSize
$report.Count
```

foreach visits each item; @() forces array collection; .Count counts records; Format-Table displays columns but should not feed a data export. Expected two rows, category Services, checks Check-1 and Check-2, result Illustrative, count 2.

```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("HTB-S21-Report-" + [guid]::NewGuid().ToString("N"))
Test-Path -LiteralPath $root
```

Expected False; if not, stop. Then:

```powershell
New-Item -ItemType Directory -Path $root -ErrorAction Stop
$path = Join-Path $root "report.json"
try {
    $report | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath $path -Encoding UTF8 -ErrorAction Stop
    $readback = @(Get-Content -LiteralPath $path -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop)
    $readback.Count -eq 2
    $readback[0].Category -eq "Services"
} catch {
    Write-Warning $_.Exception.Message
}
```

ConvertTo-Json serializes records; Depth controls nested serialization; Set-Content writes text; Raw reads one string; ConvertFrom-Json reconstructs objects; [0] selects first item; -eq checks expected values. Expected True twice. A catch handles terminating errors; -ErrorAction Stop promotes relevant nonterminating errors. Inspect error instead of assuming success. For real production reporting, choose a stable schema, timestamp, error status, and authorized storage; don't include tokens, personal information or raw secrets.

```powershell
Get-Item -LiteralPath $path | Select-Object Name,Length
Get-FileHash -LiteralPath $path -Algorithm SHA256
Get-ChildItem -LiteralPath $root -Force
```

File inventory verifies existence; a calculated hash is not independent integrity proof. If only report.json is present, remove that exact file and the empty root, verify Test-Path False, and remove the training function. Never run recursive cleanup on an uninspected path.

## Advanced engineering principles

- Parameterize inputs rather than hardcoding user paths; default to read-only operations.
- Return structured data; use Verbose for diagnostic context; avoid mixing debug output with the success stream.
- Fail clearly when dependencies are unavailable. Handle errors at appropriate boundaries; do not catch and silently discard failures.
- Keep import-time side effects minimal; importing a module executes its top-level code with the caller's privileges.
- Use versioned releases, reviewed code, signatures where appropriate, least privilege, and repeatable tests. Scope and export rules are not isolation from malicious code.
- Prefer explicit opt-in changes and ShouldProcess/WhatIf for appropriate state-changing functions. Do not assume every cmdlet supports WhatIf.
- Real-world applications include read-only configuration summaries, service status dashboards, authorized inventory and consistent validation of application deployment configuration.

## Review with answers

1. Why return objects? They compose with filtering, sorting and serialization without parsing formatted text.
2. What does a function-local variable do? It normally disappears with its scope; exporting a name does not create module state.
3. Why use a private helper? Reduce public surface and implementation coupling; not for privilege separation.
4. Why use -ErrorAction Stop? Allow relevant nonterminating errors to trigger catch rather than continuing with invalid assumptions.
5. What does successful import prove? Only load behavior; behavioral tests must verify the results.
6. Why avoid publishing real report data? It can contain private identifiers and security-relevant configuration.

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
