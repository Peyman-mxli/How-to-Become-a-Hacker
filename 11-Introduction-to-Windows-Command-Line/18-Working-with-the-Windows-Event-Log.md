# 18 — Working with the Windows Event Log

December 11, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](17-Working-with-the-Registry.md)

## Event logging foundations

An event is an identifiable occurrence in hardware or software. User, application and system activity can generate events, but not every action (such as each mouse movement or keystroke) is recorded in the Windows Event Log by default. Event logging centralizes records provided by event publishers for diagnostics, auditing and defensive monitoring. The Windows Event Log service (EventLog), normally hosted in svchost.exe and configured for automatic startup, manages channels and exposes APIs for publishers and consumers. Stopping it can disrupt Windows and monitoring; do not alter the service for this exercise.

| Channel | Typical purpose |
|---|---|
| System | OS, drivers, service failures and lifecycle |
| Security | Audited authentication, access and policy activity |
| Application | Application-generated events |
| Setup | Windows installation and setup-related component activity |
| ForwardedEvents | Events collected from other machines by configured forwarding |

Other application/service channels include PowerShell, OpenSSH, hardware and licensing. Active Directory also uses dedicated channels; do not assume all AD activity is in Setup. Audit policy and provider configuration determine what is recorded. File access auditing may require appropriate object auditing settings. Logs can be empty, disabled, inaccessible or missing.

### Levels and audit outcomes

The lesson distinguishes Error, Warning, Information, Success Audit and Failure Audit as event types. Modern event records separately expose numeric level and audit keywords.

| Standard level | Number | Interpretation |
|---|---:|---|
| Critical | 1 | Serious condition requiring attention |
| Error | 2 | Failure requiring investigation |
| Warning | 3 | Potential issue |
| Information | 4 | Informational activity |
| Verbose | 5 | Detailed tracing |

Level 0 (LogAlways) also exists in the modern schema. Actual urgency depends on context. A failed logon may be informational in level but have an Audit Failure keyword. Success and failure audit keywords are not severity levels.

### Event record anatomy

LogName identifies the channel; TimeCreated records occurrence time; ProviderName identifies the publisher/source; Id identifies an event type within its provider; RecordId identifies the individual record within its log (not a globally unique identifier); Level and LevelDisplayName describe severity; TaskDisplayName and OpcodeDisplayName add classification; Keywords describe categories including audit outcomes; UserId is a SID when available and may differ from the account described in the event data; MachineName identifies the originating machine; Message is the formatted description. Event data/XML can hold additional fields. Local display times and UTC timestamps must be normalized for cross-host correlation. Logs are normally stored in %SystemRoot%\System32\winevt\Logs as .evtx files; paths and retention are configurable. Use approved tools rather than directly modifying live files.

### Example security events from the lesson

| Provider | Event ID | Meaning |
|---|---:|---|
| Microsoft-Windows-Security-Auditing | 4624 | Successful logon |
| Microsoft-Windows-Security-Auditing | 4625 | Failed logon |
| Microsoft-Windows-Security-Auditing | 4672 | Special privileges assigned to new logon |
| Microsoft-Windows-Security-Auditing | 4799 | Security-enabled local group membership enumerated |
| Microsoft-Windows-Security-Auditing | 4634 | Logon session ended (supplemental identifier for the source's logoff example) |

Correlate events by provider, machine, time window, event-specific fields and relevant logon ID. Logon IDs are scoped to a computer and reboot interval. A single failure or privileged logon is not proof of compromise; repeated failures require context, baselines and investigation. The source presents historical example counts and timestamps, not actual current lab data. Defensive collection, access control, retention and forwarding to a SIEM support investigations and alerts. Avoid extracting sensitive material, publishing raw account data, changing logging policy or clearing logs.

## Native event log utility: wevtutil

```powershell
wevtutil /?
wevtutil el
wevtutil gl "Windows PowerShell"
wevtutil gli "Windows PowerShell"
wevtutil qe System /c:5 /rd:true /f:text
```

el enumerates channels, gl retrieves configuration (enabled flag, path, channel access descriptor, retention, maximum bytes), gli retrieves status (record count, current file size, timestamps, oldest record number), qe queries records. /c limits records; /rd:true reverses reading order to newest first; /f:text chooses readable text rather than XML. ep/gp enumerate/query publishers; epl exports, al archives an exported log. The source help also lists sl, im, um and cl for configuration/manifests/deletion; these are not part of a read-only audit. Do not clear or disable logging. Security channel reads and exports require applicable permissions; administrators or delegated access may suffice depending on policy and token. Never bypass a denial.

The lesson demonstrates export of System to an EVTX file for offline analysis. Optional example, only after verifying destination is absent and writable and the export is authorized:

```powershell
wevtutil epl System "$env:TEMP\HTB-S18-System.evtx" /ow:false
Get-WinEvent -Path "$env:TEMP\HTB-S18-System.evtx" -MaxEvents 5
```

Export writes a separate file and does not clear the original. Protect exported evidence; do not upload raw logs. This optional export is not part of the initial read-only lab.

## PowerShell: Get-WinEvent

```powershell
Get-WinEvent -ListLog *
Get-WinEvent -ListLog System,Application,Security
Get-WinEvent -LogName System -MaxEvents 5 |
    Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
Get-WinEvent -LogName Application -MaxEvents 5 -Oldest
Get-WinEvent -FilterHashtable @{LogName='Security';ID=4625} -MaxEvents 5 |
    Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
Get-WinEvent -FilterHashtable @{LogName='System';Level=1} -MaxEvents 5 |
    Select-Object -ExpandProperty Message
Get-WinEvent -FilterHashtable @{LogName='System';Level=2,3;StartTime=(Get-Date).AddDays(-7)} -MaxEvents 10 |
    Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
```

ListLog returns channel configuration objects, including LogMode, MaximumSizeInBytes, RecordCount, IsEnabled and LogName. Circular mode can overwrite old records; maximum size is not current file size. LogName queries records; MaxEvents limits returned records; default order is newest first for these logs, Oldest requests oldest first. FilterHashtable takes key/value pairs and filters at the event retrieval stage, reducing unnecessary pipeline traffic. Id and Level accept integer values; the source uses a quoted 4625 with trailing whitespace, normalized here to an integer. StartTime accepts a DateTime. Semicolons separate hashtable entries. Use Select-Object -ExpandProperty Message to retrieve the actual message text (not a Get-WinEvent parameter). Formatting goes last. Empty results may yield a no-matching-events error; distinguish that from access denied. No matches in a query is not proof nothing happened.

Both tools support authorized remote querying with suitable connectivity, rights and service configuration; no remote access beyond the assigned target needed. Windows Event Viewer provides a GUI alternative. Use filtering and forwarding to correlate authorized events in a SIEM rather than treating isolated IDs as proof of an attack.

## Required practical plan (not executed)

The source contains one mandatory acknowledgment question (30 available XP). Use the current assigned target and supplied account, not the preceding lab endpoint. Exact temporary credentials and endpoints excluded. Execute individually and inspect outputs:

```powershell
whoami
hostname
Get-Service -Name EventLog
Get-WinEvent -ListLog System,Application,Security
wevtutil el | Select-Object -First 15
wevtutil gl System
wevtutil gli System
wevtutil qe System /c:5 /rd:true /f:text
Get-WinEvent -LogName System -MaxEvents 5 | Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2,3} -MaxEvents 5 | Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625} -MaxEvents 5 | Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
```

If Security is denied, record the limitation and continue with accessible System/Application channels, without changing permissions or audit settings. If a critical or failure query yields no matches, record that observation. Prefer minimal metadata; redact personal data if sharing. No need to generate failed logons or alter/clear logs. Optional export only if explicitly chosen. No live execution verified yet. Acknowledgment pending actual practice; platform acceptance and earned XP unconfirmed. Next topic: networking operations from the Windows CLI.

## Learning aids

![Eight original panels](Assets/18-Windows-Event-Log.svg)

- [Event log architecture](Guides/Windows-Event-Log-Architecture-and-Auditing.md)
- [Query and analysis guide](Guides/PowerShell-Event-Log-Queries.md)
- [Command reference](Tools/18-Event-Log-Commands.md)
- [Three offline views](Assets/18-Event-Log-Interactive.html) — browser runtime not tested.

## Official references — checked December 11, 2026
- [Get-WinEvent (Windows PowerShell 5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-5.1)
- [FilterHashtable queries](https://learn.microsoft.com/en-us/powershell/scripting/samples/creating-get-winevent-queries-with-filterhashtable)
- [wevtutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil)
- [Windows Event Log tools](https://learn.microsoft.com/en-us/windows/win32/wes/windows-event-log-tools)
- [Events to monitor](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/Appendix-L--Events-to-Monitor)
- [Event 4624](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624)
- [Event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)
