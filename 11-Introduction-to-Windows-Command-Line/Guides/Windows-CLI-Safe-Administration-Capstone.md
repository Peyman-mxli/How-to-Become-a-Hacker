# Windows CLI Safe Administration Capstone

[Final lesson](../23-Beyond-this-Module.md)

This original, optional project is for GitHub readers. It uses fictional service records and a unique temporary workspace, so no credentials, user inventory, network probing, privilege changes or production system alterations are needed. Windows PowerShell 5.1 or PowerShell 7; ordinary user privileges. All outputs are expected, not observed.

## 1. Understand your shell

```powershell
$PSVersionTable | Select-Object PSVersion,PSEdition
Get-Command Get-ChildItem | Select-Object Name,CommandType
Get-Help Get-ChildItem -Examples
```

The dollar-prefixed automatic variable describes the running PowerShell engine. A pipe passes objects; Select-Object projects selected properties. Get-Command resolves a name, while Get-Help describes syntax. Local help availability varies; use official docs if examples are absent.

## 2. Create an isolated workspace

```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("CLI-Capstone-" + [guid]::NewGuid().ToString("N"))
Test-Path -LiteralPath $root
```

Expected False. Join-Path joins path components; GetTempPath resolves temporary storage; GUID avoids collisions. If True, stop and choose another unique path. Only after False:
```powershell
New-Item -ItemType Directory -Path $root -ErrorAction Stop
$path = Join-Path $root "report.json"
```

New-Item creates the directory; ItemType selects Directory; ErrorAction Stop prevents treating an error as success. Path names are variables rather than hardcoded personal folders.

## 3. Model object-based administration

```powershell
$services = @(
    [pscustomobject]@{Name="DemoWeb";Status="Running"},
    [pscustomobject]@{Name="DemoWorker";Status="Stopped"},
    [pscustomobject]@{Name="DemoAudit";Status="Running"}
)
$services | Sort-Object Name
$stopped = @($services | Where-Object Status -eq "Stopped")
$stopped.Count
```

Expected alphabetical DemoAudit, DemoWeb, DemoWorker and count 1. These are synthetic records, not actual services. Hashtable keys become properties in a PSCustomObject. Sort-Object selects Name for ordering; Where-Object filters by exact Status equality; array collection makes Count stable for zero, one or many results. A stopped service is not necessarily an error; check intended state.

## 4. Package output in a function

```powershell
function Get-CapstoneSummary {
    [CmdletBinding()]
    param([Parameter(Mandatory)][object[]]$InputRecords)
    [pscustomobject]@{
        Total = $InputRecords.Count
        Running = @($InputRecords | Where-Object Status -eq "Running").Count
        Stopped = @($InputRecords | Where-Object Status -eq "Stopped").Count
    }
}
$summary = Get-CapstoneSummary -InputRecords $services
$summary
```

Expected Total 3, Running 2, Stopped 1. Function defines reusable behavior; CmdletBinding enables advanced function common parameters; Mandatory requires input; object[] accepts an object array; return structured results rather than formatted text. In production, validate expected schema and status values before calculating totals.

## 5. Write and validate a report

```powershell
try {
    $summary | ConvertTo-Json | Set-Content -LiteralPath $path -Encoding UTF8 -ErrorAction Stop
    $actual = Get-Content -LiteralPath $path -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
    $actual.Total -eq 3
    $actual.Running -eq 2
    $actual.Stopped -eq 1
} catch {
    Write-Warning $_.Exception.Message
}
```

Expected True three times. ConvertTo-Json serializes; Set-Content writes text; LiteralPath avoids wildcard interpretation; Raw reads the file as a single string; ConvertFrom-Json reconstructs data; equality verifies behavior. Catch handles terminating errors. Investigate any False or warning; a file existing does not establish correct content.

```powershell
Get-Item -LiteralPath $path | Select-Object Name,Length
Get-FileHash -LiteralPath $path -Algorithm SHA256
```

Expect report.json and a nonzero size, plus a 64-character hexadecimal SHA-256 digest. Size varies with encoding and formatting. A digest alone is not independent authenticity or integrity verification.

## 6. Cleanup and record evidence

```powershell
Get-ChildItem -LiteralPath $root -Force
```

Only if the inventory contains the expected report file, remove it and the empty directory:
```powershell
Remove-Item -LiteralPath $path -ErrorAction Stop
Remove-Item -LiteralPath $root -ErrorAction Stop
Test-Path -LiteralPath $root
```

Expected False. Avoid recursive deletion; stop on unexpected files. Run in a fresh session so you can exit without affecting unrelated functions or variables.

## Troubleshooting

| Symptom | Explanation | Safe response |
|---|---|---|
| Unrecognized cmdlet | Wrong shell or version | Check PSVersion and command availability |
| Permission error | Filesystem or policy restrictions | Respect controls; use approved workspace |
| Wrong count | Filter or input shape differs | Inspect properties with Get-Member and compare expected values |
| JSON parse error | Incomplete or invalid data | Inspect training fixture; regenerate in dedicated workspace |
| Unexpected directory contents | Collision or unrelated data | Stop cleanup and inspect |
| Different hash | Different serialized bytes or encoding | Compare trusted expected content; don't infer compromise |

## Evidence checklist
Record engine version, workspace initial absence, fixture data, correct counts, JSON readback, digest calculation and exact final absence. Mark each as observed only after performing it. No real-world inventory should be published. The capstone was authored but not run.

## References and verification
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up) — official preview checked December 11, 2026; covers organization, virtualization, Windows/Linux VMs, containers, backup, server hardening and isolation. Current preview lists 22 sections; learner access and eventual section count must be checked in their interface.
- [HTB Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory) — source recommendation; already studied as portfolio Module 10.
- [Starting Point](https://app.hackthebox.com/starting-point) and [official Starting Point help](https://help.hackthebox.com/en/articles/6007919-introduction-to-starting-point) — help checked; free and premium machines coexist.
- [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines) — checked; verify that publication is permitted before sharing any challenge-specific solutions.
- [Microsoft Learn Windows PowerShell learning path](https://learn.microsoft.com/en-us/training/paths/get-started-windows-powershell/) and [scripting path](https://learn.microsoft.com/en-us/training/paths/create-modify-script-use-windows-powershell/) — checked for relevant structured follow-on study.
- [IppSec search](https://ippsec.rocks/) — checked; searchable video index.
- [UnderTheWire](https://underthewire.org/about) — checked; PowerShell-oriented wargames.
