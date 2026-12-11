# 17 — Working with the Registry

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](16-Working-with-Services.md)

## Registry architecture

The Registry is a hierarchical configuration database used by Windows, applications and services. A key is a container; it may contain subkeys and named values. A value consists of a name, type and data. The unnamed value can be shown as (Default); not every key has data in that value. Keys and value names are case-insensitive; names are not restricted to alphanumeric characters. Think of keys as directories and values as named settings, but values are not files. The lesson's Adobe installer screenshot illustrates a key with a value named DisableMaintenance; it does not establish the current target configuration.

| Predefined root | Abbreviation | Role |
|---|---|---|
| HKEY_LOCAL_MACHINE | HKLM | Machine-wide configuration |
| HKEY_CURRENT_USER | HKCU | Current security context's user configuration |
| HKEY_USERS | HKU | Loaded user hives and .DEFAULT, not simply all accounts |
| HKEY_CLASSES_ROOT | HKCR | Merged machine/user class registration view, file associations and COM |
| HKEY_CURRENT_CONFIG | HKCC | Current hardware profile view |

A root key and a hive are not strictly synonymous. A hive is a logical group with supporting backing files; some roots are views of other data. HKCU generally maps into the relevant user hive under HKU. HKCC reflects the current hardware profile under HKLM; HKCR merges machine and per-user class data. The source lists files in the system config directory, including SYSTEM, SOFTWARE, SAM, SECURITY, DEFAULT, COMPONENTS, DRIVERS and transaction-related items. User settings may be backed by NTUSER.DAT and UsrClass.dat. These are configuration data stores, not ordinary text; do not copy protected hives or edit backing files. Actual filenames and available hives vary by OS/configuration. SAM and SECURITY contain highly sensitive security information; no extraction is needed.

### Value types

| Windows type | PowerShell type (common) | Meaning |
|---|---|---|
| REG_SZ | String | Text |
| REG_EXPAND_SZ | ExpandString | Text that can contain environment-variable references |
| REG_MULTI_SZ | MultiString | Sequence of strings |
| REG_DWORD | DWord | 32-bit number |
| REG_QWORD | QWord | 64-bit number |
| REG_BINARY | Binary | Raw bytes |
| REG_NONE | Unknown | No defined data type |

Additional Windows constants include big-endian DWORD, link and resource descriptor/list types; little-endian aliases share numeric identifiers. The source describes eleven types; the common seven above are the practical provider-oriented subset. Do not assume every Win32 type is supported by every PowerShell provider operation. DWORD and QWORD data are not necessarily Boolean; interpretation belongs to the owning application.

### Read-only registry navigation

```powershell
Get-PSDrive -PSProvider Registry
Get-Item -LiteralPath 'HKCU:\Software'
Get-ChildItem -LiteralPath 'HKCU:\Software'
Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object ProductName,CurrentBuild
Get-ItemProperty -Path 'Registry::HKEY_LOCAL_MACHINE\SOFTWARE\7-Zip'
reg.exe query "HKLM\SOFTWARE\7-Zip"
```

HKCU: and HKLM: are default PowerShell Registry provider drives; other roots can be referenced using Registry:: plus the full root name. reg.exe uses native paths without the provider-drive colon. Get-Item gets a key object, Get-ChildItem enumerates subkeys (with -Recurse for descendants), and Get-ItemProperty gets named values and data, with provider metadata such as PSPath, PSParentPath, PSChildName, PSDrive and PSProvider. Get-Item | Select-Object -ExpandProperty Property lists value names. Example software queries depend on software installation and registry view; Windows can provide separate 32-bit and 64-bit views. The source's App Paths example lists application registration paths; it does not establish which applications are running.

The source discusses logon startup registrations as an example of configuration auditing. These entries describe configured launch actions, not proof that software is currently executing. RunOnce normally processes values immediately under the designated key and deletes a value before executing its command; creating a nested key does not establish the claimed execution behavior. No startup modifications, payload deployment, persistence or sensitive-value search are necessary. Use an isolated inert key for the exercise.

## Original safe practical plan (historical; actual sequence below)

The required assessment asks the learner to add and modify registry data on the assigned HTB target. The supplied login differs from the previous section. Use the assigned account and active endpoint; credentials and addresses are excluded here. The practice below uses an original current-user test key, not any existing application or startup configuration.

First confirm the account and hostname, then inspect the Registry provider drives and test that the exact practice key does not exist. If the path exists, stop and choose a different unused path. Execute one command at a time and check the output before proceeding. These were planned commands, not the actual transcript.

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

Expected final result False. This original plan is superseded by the actual practical below; optional DWORD and native-query exercises were not performed. First conceptual answer in singular form was rejected; corrected form supplied privately, acceptance not separately confirmed. 90 available XP, not confirmed earned. Public notes omit exact assessment responses, sensitive examples and temporary credentials. Next topic: event logs.

## Actual practical — December 11, 2026

The learner reported reconnecting to the assigned target using SSH. The PowerShell prompt and whoami output confirmed the assigned local training account on ICL-WIN11. No independent hostname command or host-key verification was supplied. Get-PSDrive -PSProvider Registry returned HKCU (HKEY_CURRENT_USER) and HKLM (HKEY_LOCAL_MACHINE); Used and Free fields were blank. Initial Test-Path -LiteralPath returned False for the isolated training key. New-Item returned the newly created key under HKEY_CURRENT_USER\Software with an empty Property column.

```powershell
Get-PSDrive -PSProvider Registry
Test-Path -LiteralPath "HKCU:\Software\HTB-S17-Training"
New-Item -Path "HKCU:\Software" -Name "HTB-S17-Training"
Get-ItemPropertyValue -Path "HKCU:\Software\HTB-S17-Training" -Name "TrainingStatus"
Set-ItemProperty -Path "HKCU:\Software\HTB-S17-Training" -Name "TrainingStatus" -Value "Completed"
Get-ItemPropertyValue -Path "HKCU:\Software\HTB-S17-Training" -Name "TrainingStatus"
Rename-ItemProperty -Path "HKCU:\Software\HTB-S17-Training" -Name "TrainingStatus" -NewName "CourseStatus"
Get-ItemPropertyValue -Path "HKCU:\Software\HTB-S17-Training" -Name "CourseStatus"
Remove-ItemProperty -Path "HKCU:\Software\HTB-S17-Training" -Name "CourseStatus"
Test-Path "HKCU:\Software\HTB-S17-Training"
Remove-Item -Path "HKCU:\Software\HTB-S17-Training"
Test-Path "HKCU:\Software\HTB-S17-Training"
```

The creation of the named value is evidenced by the initial readback Draft; the exact creation command and its output were not supplied. The observed readbacks were Draft, Completed, and Completed (under the renamed CourseStatus value). Remove-ItemProperty returned without visible error; Test-Path True confirmed that the key remained after the named-value removal. An independent check of the removed value or pre-deletion inventory was not supplied. Remove-Item returned without visible error, and final Test-Path False confirmed the training key was absent. No -Force or -Recurse was used for deletion. No startup keys or existing configuration were targeted. The required add/modify exercise is complete. The actual route differed from the optional plan: no DWORD creation, native reg.exe query, or separate hostname command was evidenced. No new tool installation was needed. All three assessment responses supplied privately; platform acceptance and earned XP remain unconfirmed.



## Learning aids

![Eight original panels](Assets/17-Registry.svg)

- [Registry structure](Guides/Windows-Registry-Structure-and-Types.md)
- [Registry lifecycle](Guides/PowerShell-Registry-Lifecycle.md)
- [Command reference](Tools/17-Registry-Commands.md)
- [Three offline views](Assets/17-Registry-Interactive.html) — browser runtime not tested.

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
