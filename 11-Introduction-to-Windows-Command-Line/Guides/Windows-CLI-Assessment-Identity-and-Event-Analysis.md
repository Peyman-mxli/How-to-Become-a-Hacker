# Windows CLI Assessment — Identity, Modules and Defensive Event Analysis

[Assessment overview](../22-Skills-Assessment.md)

## Concepts
A workstation has local identities; Active Directory stores domain objects managed by domain controllers. A domain user has multiple attributes: GivenName (first/given name), Surname (family name), Name (directory display/naming property), SamAccountName (legacy logon identifier) and UserPrincipalName (often user@domain). These fields are not interchangeable. Read directory data only when explicitly authorized; filter on the server and return necessary fields. Never export private directory data in a public portfolio.

Get-Module shows loaded modules; -ListAvailable inspects discoverable modules. Get-Command -Module selects commands associated with a module. Import-Module executes initialization code, so verify provenance before loading. Get-Help shows documentation but is not proof of safe behavior. Practice with the benign TrainingModule from Section 21 rather than unknown code.

## Optional lab A — Synthetic directory query
```powershell
$directory = @([pscustomobject]@{GivenName="Avery";Surname="Example";SamAccountName="avery.demo"},[pscustomobject]@{GivenName="Jordan";Surname="Exampleton";SamAccountName="jordan.demo"})
$directory | Where-Object { $_.Surname -eq "Example" } | Select-Object GivenName,Surname
```

Expected Avery / Example only. -eq is equality, whereas -like with wildcards can match additional values. A real Get-ADUser query uses its -Filter parameter (AD filter language) to select attributes on the server rather than loading the entire directory. No AD queries or module installation are necessary here.

## Event 4625 — failed logon
Windows Security auditing records failed logon attempts when applicable auditing is configured. Event 4625 is a failed account logon on the computer where the attempt occurred, not proof of a successful intrusion. TargetUserName identifies the failed account; SubjectUserName can describe the initiating context. TargetDomainName, LogonType, IpAddress, Status, SubStatus and TimeCreated provide correlation. Values may be absent or placeholders. The event's UserID filter is not the same as TargetUserName. Fixed property array indexes can be fragile; named XML fields are preferable.

Use an authorized system's Security log only with proper access. A general defensive sample for recent failed logons:
```powershell
$start = (Get-Date).AddHours(-1)
Get-WinEvent -FilterHashtable @{LogName="Security";Id=4625;StartTime=$start} -MaxEvents 100 | Select-Object TimeCreated,Id,RecordId
```

Get-Date returns current time; AddHours subtracts an hour; FilterHashtable lets the provider filter the Security channel, numeric ID and time; MaxEvents bounds returned records. Select-Object projects timestamps and identifiers. A cap may truncate relevant events; choose a suitable window and document limitations. No records may mean absence in selected scope, not absence of attacks. Access denied is a permission condition, not an invitation to bypass controls.

For actual authorized analysis, XML parsing can identify named fields: cast an event's ToXml() output to [xml], then inspect Event.EventData.Data and each node's Name and text. Prefer name-based extraction over numeric indexes. Group by account, compare event timestamps and source context, distinguish repeated failures against one account from password spraying across many accounts. Do not infer intent solely from frequency.

## Optional lab B — Analyze synthetic failure bursts
All times, account names and source values below are fabricated. No log access or authentication attempts.
```powershell
$events = @(
    [pscustomobject]@{Time=[datetime]"2026-01-01T10:00:00";TargetUser="DemoA";Source="Fixture1"},
    [pscustomobject]@{Time=[datetime]"2026-01-01T10:00:03";TargetUser="DemoA";Source="Fixture1"},
    [pscustomobject]@{Time=[datetime]"2026-01-01T10:00:07";TargetUser="DemoA";Source="Fixture1"},
    [pscustomobject]@{Time=[datetime]"2026-01-01T11:00:00";TargetUser="DemoB";Source="Fixture2"},
    [pscustomobject]@{Time=[datetime]"2026-01-01T14:00:00";TargetUser="DemoB";Source="Fixture2"}
)
$events | Group-Object TargetUser | Sort-Object Count -Descending | Select-Object Name,Count
```

Expected DemoA 3; DemoB 2. Group-Object produces groups with Name, Count and Group fields; Sort-Object ranks by Count. Now measure elapsed time rather than relying on count:
```powershell
$events | Group-Object TargetUser | ForEach-Object {
    $ordered = @($_.Group | Sort-Object Time)
    [pscustomobject]@{
        Account = $_.Name
        Count = $_.Count
        SpanSeconds = ($ordered[-1].Time - $ordered[0].Time).TotalSeconds
    }
}
```

Expected DemoA count 3, span 7 seconds; DemoB count 2, span 10800 seconds. Index 0 is first, -1 is last; subtract datetime values to get TimeSpan; TotalSeconds includes the full interval. This simple whole-group span is a teaching approximation, not a sliding-window detector: a long group may contain a short burst. A production detector should define time windows, minimum counts, account/source grouping, deduplication, retention, baselines and exception handling. Do not treat sample thresholds as universal.

## Troubleshooting and review
- Missing AD cmdlet: inspect installed/discoverable modules and use approved environment; do not install or elevate merely for this exercise.
- No security log access: document denial and request authorized access.
- Many events but unclear account: distinguish target fields from subject and machine names.
- Timestamp confusion: normalize timezone and distinguish event time from collection time.
- Frequent failures: possible stale credentials, service configuration, scanner noise or malicious activity; correlate additional evidence.
- A matching answer found in a walkthrough is a candidate, not proof from the assigned instance.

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
