# PowerShell pipelines and content search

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
