# PowerShell objects and filtering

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
