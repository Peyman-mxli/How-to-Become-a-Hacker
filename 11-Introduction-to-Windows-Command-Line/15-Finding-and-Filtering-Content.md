# 15 — Finding & Filtering Content

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](14-Files-and-Directories-PowerShell.md)

## Objects and members

A class describes a type; an object is an instance. Properties expose state/data; methods implement behavior. PowerShell uses .NET objects and extended type information. Text is itself a string object; native commands often produce text rather than structured records. The source uses a computer analogy and a LocalUser example.

```powershell
Get-LocalUser -Name Administrator | Get-Member
Get-LocalUser -Name Administrator | Select-Object -Property *
Get-LocalUser | Select-Object -Property Name,PasswordLastSet
Get-LocalUser | Sort-Object -Property Name | Group-Object -Property Enabled
```

These are illustrative read-only queries on authorized Windows systems; localized or renamed built-in accounts require appropriate names. Get-Member (gm) shows type and member definitions (including Method and Property); it does not return each property's current value. The source type is Microsoft.PowerShell.Commands.LocalUser. Example methods: Clone(), Equals(), GetHashCode(), GetType(), ToString(). Properties: AccountExpires, Description, Enabled, FullName, LastLogon, Name, ObjectClass, PasswordChangeableDate, PasswordExpires, PasswordLastSet, PasswordRequired, PrincipalSource, SID, UserMayChangePassword. Nullable dates can be absent; blank dates are not proof of a blank password. Select-Object projects properties, Sort-Object orders, Group-Object produces groups and counts. The source example has four disabled and one enabled account; illustrative only, not a live inventory.

## Filtering and display

The supplied lesson uses service objects to demonstrate reducing very large property sets. Use service inventory for authorized administrative review, not evading protection. The source's security-service scenario illustrates filtering by display name and reading state and dependencies; no defensive evasion, service disabling or access changes are necessary.

```powershell
Get-Service | Select-Object -Property *
Get-Service | Select-Object DisplayName,Name,Status | Sort-Object DisplayName | Format-List
Get-Service | Where-Object Status -eq Running | Select-Object Name,Status
Get-Service | Where-Object DisplayName -like '*Print*' | Select-Object Name,DisplayName,Status
```

Service fields shown by the source include Name, DisplayName, Status, StartType, RequiredServices, DependentServices, CanStop and CanPauseAndContinue. These vary by PowerShell version and service. CanStop is a capability/state indication, not proof that the current user is authorized to stop a service. Status alone cannot establish security effectiveness. Format-List (fl) and Format-Table (ft) generate display records; put formatting last rather than sending formatting records to further object analysis.

### Operators

| Operator | Meaning | Benign example |
|---|---|---|
| -eq | Equality | 'Ready' -eq 'ready' |
| -ceq | Case-sensitive equality | 'Ready' -ceq 'ready' |
| -ne | Not equal | 3 -ne 4 |
| -like | Wildcard pattern | 'report.txt' -like '*.txt' |
| -match | Regex pattern | 'report.txt' -match '\.txt$' |
| -contains | Collection membership | @('txt','md') -contains 'md' |
| -in | Membership, value on left | 'md' -in @('txt','md') |
| -not | Boolean negation | -not $false |
| -and / -or | Combine conditions | (3 -gt 1) -and (3 -lt 5) |
| -gt / -ge / -lt / -le | Numeric/ordered comparisons | 3 -ge 2 |

Clarifications to the course: normal string comparisons are case-insensitive; -ceq is explicit case-sensitive equality. -contains is membership rather than substring search. -not negates Boolean conversion (not exclusively blank or missing properties); use explicit null comparisons for null testing. Greater-than-or-equal is -ge, not -gte. Wildcards and regex are different pattern languages. Where-Object filters records by conditions; Select-Object chooses fields or a subset by index/count. In a script block, $_ (or $PSItem) is the current input object.

## Pipelines and conditional chains

A pipeline passes success-stream output from one command into compatible input parameters of the next. Processing flows left to right, often streaming record by record rather than waiting for each complete dataset. Sorting can buffer input. A pipe at the end of a line supports multiline continuation in Windows PowerShell 5.1. PowerShell 7 also supports a pipe at the beginning of a continuation line.

```powershell
Get-Process |
    Where-Object { $_.CPU -gt 0 } |
    Select-Object ProcessName,Id,CPU
Get-Process | Measure-Object
Get-Process | Select-Object -ExpandProperty ProcessName | Sort-Object -Unique | Measure-Object
```

The source demonstrates Get-Process | sort | unique | measure-object and an illustrative count of 113. For counting distinct names reliably, explicitly project ProcessName and deduplicate the strings. Get-Unique needs sorted input and has case-sensitive behavior by default; do not equate arbitrary object uniqueness with distinct process names. Measure-Object produces a measurement object whose Count property is the count. Counting process instances and distinct names are different tasks. The source also demonstrates filtering process CPU/path before resolving file objects; process paths may be unavailable depending on access or process lifetime.

### Pipeline chain operators (PowerShell 7+)

A chain uses success/failure status to conditionally run another pipeline. It is not equivalent to passing objects through a pipe. && runs the right side on success; || runs the right side on failure. Microsoft documents success evaluation using $? and native exit status. Windows PowerShell 5.1 does not parse these chain operators. Use existing if/try/catch syntax rather than installing a new shell just for this lesson.

```powershell
# PowerShell 7+ only, illustrative local file
Get-Content .\sample.txt && Write-Output "Read succeeded"
Get-Content .\sample.txt || Write-Output "Read failed"

# Windows PowerShell 5.1-compatible
try {
    Get-Content -LiteralPath ".\sample.txt" -ErrorAction Stop
    Write-Output "Read succeeded"
} catch {
    Write-Output "Read failed"
}
```

The supplied examples pair a file read with ping; a local message is substituted to avoid unnecessary external traffic. The successful-read && example executes the second command; successful-read || skips it, while failed-read || runs it. The success state is not based on how many records a command returns.

## Finding and filtering file content

The source introduces recursive file enumeration, extension filters and text matching. It compares Select-String (sls) with grep and findstr, mentions Snaffler and WinPEAS, and discusses potentially sensitive profile data, shell history, clipboard, scheduled tasks and application data. These are security-sensitive data sources; minimize access, keep secrets out of console logs and public documentation, and use approved defensive audits rather than collecting another user's credentials or disabling safeguards. Examples below use a learner-owned sample folder and non-sensitive keywords. No external tools or credential collection needed.

```powershell
Get-ChildItem -LiteralPath ".\Training" -File -Recurse
Get-ChildItem -LiteralPath ".\Training" -File -Recurse -Filter "*.txt"
Get-ChildItem -LiteralPath ".\Training" -File -Recurse |
    Where-Object { $_.Name -like "*.txt" -or $_.Name -like "*.md" }
Get-ChildItem -LiteralPath ".\Training" -File -Recurse |
    Where-Object { $_.Extension -in @(".txt",".py",".ps1",".md",".csv") } |
    Select-Object FullName,Length
Get-ChildItem -LiteralPath ".\Training" -File -Recurse -Filter "*.txt" |
    Select-String -Pattern "TODO","Training" -SimpleMatch |
    Select-Object Path,LineNumber,Line
```

-File excludes directories. Recursive traversal visits descendants; -Filter is provider-side matching and can reduce enumeration overhead. Where-Object handles richer conditions and OR logic. Select-String defaults to regex and case-insensitive matching; -SimpleMatch treats the patterns literally; -CaseSensitive opts into case sensitivity. Path, LineNumber and Line are MatchInfo properties. It may return one MatchInfo per matching line; -AllMatches records multiple regex matches on a line. A keyword hit is not proof of meaning. The source's recursive examples use -ErrorAction SilentlyContinue to suppress nonterminating errors; this may hide omissions, not bypass access checks or guarantee complete results. Prefer reporting errors and respecting authorization. No secret values from the source reproduced.

### Optional safe practice (not executed)

Read-only object exercises can be performed in Windows PowerShell without a new SSH connection or changes. For example Get-Process | Get-Member, then Get-Process | Select-Object -First 5 -Property ProcessName,Id,CPU. An entirely in-memory text search is possible with @('Training: ready','Review: pending') | Select-String -Pattern 'Training' -SimpleMatch. All examples are illustrative; no current learner execution for Section 15 verified. The source includes three conceptual questions and no mandatory practical submission. All three responses supplied privately, 90 available question XP; acceptance unconfirmed. Next topic: services and processes.

## Learning aids

![Eight original panels](Assets/15-Finding-and-Filtering-Content.svg)

- [Objects and filtering](Guides/PowerShell-Objects-and-Filtering.md)
- [Pipelines and content search](Guides/PowerShell-Pipelines-and-Content-Search.md)
- [Command reference](Tools/15-Finding-and-Filtering-Commands.md)
- [Three offline views](Assets/15-Finding-and-Filtering-Interactive.html) — browser runtime not tested.

## References
- [Get-Member](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-member)
- [Select-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-object)
- [Where-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/where-object)
- [Comparison operators (5.1)](https://learn.microsoft.com/en-us/PowerShell/module/microsoft.PowerShell.core/about/about_comparison_operators?view=powershell-5.1)
- [Pipelines](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipelines)
- [Pipeline chain operators](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipeline_chain_operators)
- [Get-Unique](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-unique)
- [Sort-Object (5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/sort-object?view=powershell-5.1)
- [Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
- [Select-String](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-string)
