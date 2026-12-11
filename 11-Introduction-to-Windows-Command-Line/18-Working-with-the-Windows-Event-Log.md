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

## Original practical plan (historical; actual transcript below)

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

If Security is denied, record the limitation and continue with accessible System/Application channels, without changing permissions or audit settings. If a critical or failure query yields no matches, record that observation. Prefer minimal metadata; redact personal data if sharing. No need to generate failed logons or alter/clear logs. Optional export only if explicitly chosen. The required practical was subsequently completed; see the actual sequence below. Optional examples remain unverified.

## Actual practical — December 11, 2026

The learner reported connecting by SSH to the newly assigned lab target. whoami and hostname confirmed the assigned student identity and ICL-WIN11. Independent SSH host-key validation was not supplied. All 11 planned milestones were completed using read-only queries; no permission escalation, log clearing, policy changes, failed-logon generation, or export was required.

```powershell
whoami
hostname
Get-Service -Name EventLog
Get-WinEvent -ListLog System,Application,Security
wevtutil el | Select-Object -First 15
wevtutil gl System
wevtutil gli System
wevtutil qe System /c:5 /rd:true /f:text
Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2,3} -MaxEvents 5 | Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625} -MaxEvents 5 | Select-Object TimeCreated,Id,LevelDisplayName,ProviderName
```

### Verified observations

- EventLog service Running.
- System: 12,454 records; Application: 7,034; Security: 29,877. Total 49,365 at initial observation. All Circular, maximum 20,971,520 bytes (20 MiB) each.
- Native enumeration returned 15 channel names; this does not establish whether each is enabled.
- System configuration: enabled, Admin, System isolation, default EVTX path, retention false, autoBackup false, maximum 20 MiB.
- System status: 7,409,664 bytes (7.0664 MiB, 35.33% of maximum configured file size, not exact internal utilization), 12,457 records, oldest record number 1. Net increase of three records from the earlier query.
- Five most recent System events: DNS Client 1014 (resolution timeout), two DNS Client 8020 (registration failures), NETLOGON 5823 (successful computer-account password change), Kernel-General 16 (hive access-history maintenance). Three warnings and two informational events. Root cause of DNS warnings not established; no repair attempted. Computer-account password change does not mean the interactive user's password changed. Hive maintenance does not establish log tampering.
- Severity filter returned five warnings: 1014 twice, 8020 twice, and DistributedCOM 10016 once. No Critical or Error among these five matches; no claim about entire log.
- Security ID filter succeeded without access denial. Five 4625 records returned, all Information, provider Microsoft-Windows-Security-Auditing. Historical sample timestamps: November 19, 2022 (one), November 25, 2022 (three), November 28, 2022 (one). Two November 25 records were seven seconds apart. These are historical failed-logon events, not evidence of today's connection or proof of attack. No underlying account details were retrieved by this projection.
- The actual native query satisfied the recent-event milestone. Separate unfiltered Get-WinEvent System query, time-window filter, and EVTX export were examples, not verified executed. Exact transient addresses, credentials, raw security records and channel ACL omitted.

Required practical acknowledgment supplied privately. Platform acceptance and earned XP not independently confirmed. Next: Section 19, networking operations.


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
