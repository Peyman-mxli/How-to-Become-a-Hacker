# Windows Event Log architecture and auditing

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

## Official references — checked December 11, 2026
- [Get-WinEvent (Windows PowerShell 5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-5.1)
- [FilterHashtable queries](https://learn.microsoft.com/en-us/powershell/scripting/samples/creating-get-winevent-queries-with-filterhashtable)
- [wevtutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil)
- [Windows Event Log tools](https://learn.microsoft.com/en-us/windows/win32/wes/windows-event-log-tools)
- [Events to monitor](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/Appendix-L--Events-to-Monitor)
- [Event 4624](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624)
- [Event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)
