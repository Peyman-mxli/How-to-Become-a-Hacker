# Windows CLI Assessment — Local Evidence and Object Filtering

[Assessment overview](../22-Skills-Assessment.md)

## Goals
Understand session identity, file paths and attributes, local account counts, registry metadata and native process output. All exercises use a local owned Windows computer or synthetic data, never another person's profile. No external dependencies or elevation required for the synthetic exercises.

### Session and paths
```powershell
whoami
hostname
$PSVersionTable.PSVersion
Get-Location
$env:USERPROFILE
```

whoami returns the current identity; hostname returns the machine name; PSVersion identifies the running shell; Get-Location displays the provider location; USERPROFILE is an environment value. These describe different things. When using SSH, authenticate only with an assigned account, validate host key, and never put secrets in command arguments. A password prompt normally does not echo typed characters. Exit ends a shell/session depending on context.

### Optional lab A: isolated file evidence
Create a fresh temporary directory only if absent. All outputs are illustrative.
```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("CLI-Evidence-" + [guid]::NewGuid().ToString("N"))
Test-Path -LiteralPath $root
```

Expected False. Join-Path joins components; GetTempPath gets the OS temp directory; GUID reduces collisions. Stop if the path already exists.
```powershell
New-Item -ItemType Directory -Path $root -ErrorAction Stop
$sub = Join-Path $root "Notes"
New-Item -ItemType Directory -Path $sub -ErrorAction Stop
$a = Join-Path $root "visible.txt"
$b = Join-Path $root "hidden.txt"
$c = Join-Path $sub "training-note.txt"
Set-Content -LiteralPath $a -Value "Example"
Set-Content -LiteralPath $b -Value "Hidden training fixture"
Set-Content -LiteralPath $c -Value "Training result"
(Get-Item -LiteralPath $b).Attributes = (Get-Item -LiteralPath $b).Attributes -bor [IO.FileAttributes]::Hidden
```

New-Item creates the isolated directories. Set-Content writes harmless text. The Attributes assignment adds Hidden using bitwise OR, preserving other bits; do not change attributes outside the fixture. Windows supports the Hidden attribute; use Windows for this lab.
```powershell
Get-ChildItem -LiteralPath $root -File
Get-ChildItem -LiteralPath $root -File -Hidden
(Get-ChildItem -LiteralPath $root -File -Hidden | Measure-Object).Count
Get-ChildItem -LiteralPath $root -File -Recurse -Force -Filter "*.txt" | Select-Object Name,Length
```

Expected first listing visible.txt, hidden listing hidden.txt, count 1, recursive inventory three files. File excludes directories, Hidden filters the attribute, Measure-Object counts input objects, Recurse visits descendants, Force includes hidden entries, Filter restricts filename at provider level, Select-Object returns fields. Force does not override access restrictions.
```powershell
Get-Content -LiteralPath $c
Get-ChildItem -LiteralPath $root -Force -Recurse | Select-Object FullName,Attributes
```

Expected Training result and exactly the three created files plus Notes folder. If inventory matches, clear only the training hidden file's Hidden bit, then remove exact files and empty directories:
```powershell
(Get-Item -LiteralPath $b -Force).Attributes = (Get-Item -LiteralPath $b -Force).Attributes -band (-bnot [IO.FileAttributes]::Hidden)
Remove-Item -LiteralPath $a,$b,$c -ErrorAction Stop
Remove-Item -LiteralPath $sub -ErrorAction Stop
Remove-Item -LiteralPath $root -ErrorAction Stop
Test-Path -LiteralPath $root
```

Expected False. Stop on unexpected paths or failure; never recursively delete an uninspected directory.

### Optional lab B: account and process filtering with fictional records
```powershell
$accounts = @([pscustomobject]@{Name="TrainingA";Enabled=$true},[pscustomobject]@{Name="TrainingB";Enabled=$false},[pscustomobject]@{Name="ExampleSystem";Enabled=$true})
($accounts | Where-Object { $_.Name -notin @("ExampleSystem") } | Measure-Object).Count
```

Expected 2. $_ is current object; -notin tests nonmembership in a collection. Enabled status is irrelevant unless explicitly requested. Get-LocalUser enumerates local accounts on supported Windows; it does not enumerate every AD user or active logon. On a 64-bit system the LocalAccounts module is unavailable in 32-bit PowerShell.
```powershell
$processes = @([pscustomobject]@{ImageName="alpha-demo.exe";PID=10},[pscustomobject]@{ImageName="zeta-demo.exe";PID=20},[pscustomobject]@{ImageName="beta-demo.exe";PID=30})
$processes | Sort-Object ImageName -Descending
$processes | Where-Object ImageName -like "zeta*" | Select-Object -ExpandProperty ImageName
```

Expected descending zeta, beta, alpha, then zeta-demo.exe. Sort-Object compares a named property; -Descending reverses order; -like supports wildcard; ExpandProperty emits the scalar string. Native tasklist /FO CSV returns CSV text. In PowerShell tasklist.exe /FO CSV | ConvertFrom-Csv can produce objects, but field names may be localized. Inspect headers before selecting a property. In CMD sort /R sorts raw text in reverse; table headers can affect interpretation.

### Read-only metadata examples
```powershell
systeminfo
Get-ItemPropertyValue -LiteralPath "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion" -Name ProductName
```

systeminfo reports host and OS information; registry provider HKLM refers to machine settings. Name selects a registry value, not a child key. ProductName is an innocuous example; RegisteredOwner identifies registration metadata, not ownership of files or current identity. Some metadata may be stale. Keep actual host details private.

## Review answers
1. Is -Force a permission bypass? No.
2. What makes a hidden-file count precise? Filter Hidden and File; specify recursion only when required.
3. Does a nonempty file prove its content? No, validate the expected benign file.
4. Does disabled account status mean the account no longer exists? No.
5. Why sort by object property rather than formatted rows? Avoid headings, column widths and mixed fields.
6. Is hostname equivalent to user identity? No.

## Official references
- [Get-ChildItem (5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-5.1)
- [Get-LocalUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localuser)
- [Get-ItemPropertyValue](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-itempropertyvalue)
- [systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo)
- [tasklist](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist)
- [Get-Command](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command)
- [Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser)
- [Get-WinEvent (5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-5.1)
- [Event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)
- [FilterHashtable](https://learn.microsoft.com/en-us/powershell/scripting/samples/creating-get-winevent-queries-with-filterhashtable)
