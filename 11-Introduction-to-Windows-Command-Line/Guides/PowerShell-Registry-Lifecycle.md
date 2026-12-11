# PowerShell registry lifecycle

## Commands and safe practical plan (not yet executed)

The required assessment asks the learner to add and modify registry data on the assigned HTB target. The supplied login differs from the previous section. Use the assigned account and active endpoint; credentials and addresses are excluded here. The practice below uses an original current-user test key, not any existing application or startup configuration.

First confirm the account and hostname, then inspect the Registry provider drives and test that the exact practice key does not exist. If the path exists, stop and choose a different unused path. Execute one command at a time and check the output before proceeding. These are planned commands only.

```powershell
whoami
hostname
Get-PSDrive -PSProvider Registry
Test-Path -LiteralPath 'HKCU:\Software\HTB-S17-Training'
New-Item -Path 'HKCU:\Software' -Name 'HTB-S17-Training'
New-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' -Name 'TrainingStatus' -PropertyType String -Value 'Draft'
New-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' -Name 'Revision' -PropertyType DWord -Value 1
Get-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' | Select-Object TrainingStatus,Revision
Set-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' -Name 'TrainingStatus' -Value 'Reviewed'
Set-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' -Name 'Revision' -Value 2
Get-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' | Select-Object TrainingStatus,Revision
reg.exe query "HKCU\Software\HTB-S17-Training"
reg.exe query "HKCU\Software\HTB-S17-Training" /f "Reviewed" /d /t REG_SZ
```

Expected values after creation: Draft and 1. Expected after modification: Reviewed and 2. reg.exe displays type and data (DWORD commonly in hexadecimal, 0x2 = decimal 2). Verify actual outputs rather than assume success.

| Operation | Cmdlet or native subcommand |
|---|---|
| Create a key | New-Item |
| Create a named value | New-ItemProperty |
| Read a key | Get-Item |
| List subkeys | Get-ChildItem |
| Read value names/data | Get-ItemProperty |
| Change named value data | Set-ItemProperty |
| Change unnamed/default data | Set-Item (Registry provider) |
| Rename a value | Rename-ItemProperty |
| Remove a named value | Remove-ItemProperty |
| Remove a key | Remove-Item |
| Native read/search | reg.exe query |
| Native create/change | reg.exe add |
| Native deletion | reg.exe delete |

-Path and -LiteralPath identify keys; the latter avoids wildcard interpretation. -Name names an entry, -PropertyType specifies the Registry provider type at creation, -Value supplies data. No -Force necessary for an unused key. Set-ItemProperty is used only on the newly created entries. reg query supports /v for a named entry, /ve for unnamed entry, /s for recursive query, /f pattern, /k key-name search, /d data-only search, /t type, /c case-sensitive matching and /e exact matching. Use only the dedicated key; a search for sensitive material across unrelated users is not part of the practical. reg add /v identifies the entry, /t sets type and /d sets data; native write operations require the same scoped authorization. Registry backup/export can be appropriate before approved changes to existing settings, but there are no existing settings to modify in this isolated exercise.

### Cleanup plan

Verify the expected key has only the two created entries and no child keys before removal. Do not remove a preexisting path. If unexpected entries appear, stop. Remove only the named training entries; verify they are absent, then remove the empty key and verify the path no longer exists. Never use -Recurse or -Force on an unknown registry key.

```powershell
Get-Item -LiteralPath 'HKCU:\Software\HTB-S17-Training'
Get-ChildItem -LiteralPath 'HKCU:\Software\HTB-S17-Training'
Remove-ItemProperty -LiteralPath 'HKCU:\Software\HTB-S17-Training' -Name 'TrainingStatus','Revision'
(Get-Item -LiteralPath 'HKCU:\Software\HTB-S17-Training').Property
Remove-Item -LiteralPath 'HKCU:\Software\HTB-S17-Training'
Test-Path -LiteralPath 'HKCU:\Software\HTB-S17-Training'
```

Expected final result False. No practical command has been verified yet. First conceptual answer in singular form was rejected by learner-provided screenshot; plural form suggested privately, acceptance not separately confirmed. Two conceptual answers supplied privately; practical acknowledgment pending. Source has three questions, 90 available XP, not confirmed earned. Next topic: event logs. No exact assessment answers, sensitive source examples or temporary credentials published.

## Official references (verified December 10, 2026)
- [Registry structure](https://learn.microsoft.com/en-us/windows/win32/sysinfo/structure-of-the-registry/)
- [Predefined keys](https://learn.microsoft.com/en-us/windows/win32/sysinfo/predefined-keys)
- [Registry hives](https://learn.microsoft.com/en-us/windows/desktop/SysInfo/registry-hives)
- [Registry value types](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-value-types)
- [Registry provider, Windows PowerShell 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_registry_provider?view=powershell-5.1)
- [New-ItemProperty, 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/new-itemproperty?view=powershell-5.1)
- [Registry entries](https://learn.microsoft.com/en-us/powershell/scripting/samples/working-with-registry-entries)
- [reg query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-query)
- [reg add](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-add)
- [Run and RunOnce semantics](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys)
