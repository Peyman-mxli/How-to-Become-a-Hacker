# PowerShell command and object-pipeline reference

[Lesson](../09-Interacting-with-Windows.md) · [PowerShell 101](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/01-getting-started)

Windows PowerShell 5.1 uses .NET Framework; modern PowerShell uses modern .NET. $PSVersionTable identifies version. Cmdlets use Verb-Noun; tab completes parameters. Objects retain properties through pipelines. External commands typically produce text. Format-Table/Format-List belong at presentation end.

~~~powershell
Get-ChildItem -LiteralPath "$HOME\Documents" -File |
  Where-Object { $_.Length -gt 1024 } |
  Select-Object Name,Length
Get-Alias
Get-Alias -Name cd
Get-Alias -Definition Get-ChildItem
Get-Alias -Definition ipconfig.exe
Get-Alias | Where-Object { $_.Definition -like '*ipconfig*' } | Select-Object Name,Definition
Get-Help Get-ChildItem -Examples
Get-Help Get-ChildItem -Online
Get-Module
Get-Module -ListAvailable
Get-LocalGroup | Select-Object Name,SID
~~~
LiteralPath avoids wildcard interpretation; -File selects files; -Recurse traverses descendants; $_ current object; -gt greater than; Length bytes. Aliases cd/sl=Set-Location, ls/gci=Get-ChildItem, ?=Where-Object, %=ForEach-Object, cat=Get-Content. Names vary by platform/profile; prefer full names in scripts. New-Alias -Name Show-Files -Value Get-ChildItem defines temporary example if unused; not needed here. ifconfig is lab-specific alias for ipconfig.exe. Get-Help may show generated help; Update-Help optional, not required. Get-Module loaded vs -ListAvailable discoverable. ISE legacy Windows PowerShell; VS Code already available. Review scripts before invocation and approved modules before import; no download-and-execute, no external PowerView required. LocalAccounts module availability varies. No actual execution, install or configuration changes.
