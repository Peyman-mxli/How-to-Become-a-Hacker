# Section 22 — Windows CLI Evidence Command Reference

[Assessment overview](../22-Skills-Assessment.md)

This is an independent reference, not an assessment solution sheet. Apply commands to authorized resources; examples do not contain lab credentials, target identifiers or flags.

| Command / token | Meaning and output |
|---|---|
| ssh | Authorized remote shell; interactive authentication and host-key verification |
| whoami | Current identity, not hostname |
| hostname | Computer name |
| Get-Location | Current provider path |
| $env:USERPROFILE | Current profile directory |
| Get-Content -LiteralPath $approvedFile | Read designated benign file; exact path |
| Get-ChildItem -File -Hidden | Hidden files only, current scope |
| -Force | Include hidden/system entries; no permission bypass |
| -Recurse | Visit child directories; use only when requested |
| -Filter "*.txt" | Provider-level filename filter |
| Where-Object | Select objects matching a predicate |
| $_ | Current pipeline object |
| .Length | File size in bytes |
| -gt 0 | Greater than zero; not content validation |
| Measure-Object | Count input objects by default |
| .Count | Object count |
| Get-LocalUser | Local account inventory where supported |
| -notin @("ExampleSystem") | Exclude specified exact names |
| systeminfo | System metadata including registration data |
| Get-ItemPropertyValue -LiteralPath $key -Name $valueName | Read one registry value |
| Get-Module | Loaded module list |
| Get-Module -ListAvailable | Discoverable modules |
| Get-Command -Module TrainingModule | List commands associated with known module |
| Import-Module | Load reviewed module; executes initialization |
| Get-ADUser -Filter | Authorized server-side user attribute selection |
| GivenName / Surname | Directory attributes, not account passwords |
| tasklist.exe /FO CSV | Native process inventory as CSV |
| Sort-Object ImageName -Descending | Sort named property in reverse order |
| sort.exe /R | Native reverse textual sorting on Windows |
| Get-WinEvent -FilterHashtable | Select log events by provider-side criteria |
| Id=4625 | Failed account logon event ID |
| StartTime / MaxEvents | Bound event query by time and returned count |
| Group-Object TargetUser | Group structured synthetic events by account |
| TimeCreated | Event timestamp |
| TargetUserName | Failed target account, distinguish from subject |
| [xml] / ToXml() | Parse event XML and inspect named fields |

## Review workflow
Identify current environment; select a narrowly scoped resource; obtain objects; filter, project and count; inspect output and errors; confirm evidence against the actual question. Do not claim acceptance, exact answers or XP without evidence. No new live lab commands were run for this section.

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
