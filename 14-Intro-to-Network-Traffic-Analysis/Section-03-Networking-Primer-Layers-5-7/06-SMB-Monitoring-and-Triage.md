# SMB authentication failures and defensive investigation

[Class index](README.md)

Repeated authentication failures on SMB might be a stale service credential, misconfiguration, user error, a legitimate test or an unauthorized attempt. A capture's repeated Session Setup failure can justify investigation, but encrypted SMB/QUIC can hide message content. If visible, STATUS_LOGON_FAILURE (0xC000006D) indicates failure, not uniquely proven cause. Correlate Windows audit Event 4625 (failed logon) and 4624 (success) where audit policy enabled, asset role, source IP, account status, time, service owner and approved ticket. Event 4625 can arise from many services, not exclusively SMB; associate network evidence and logon type appropriately.

| Example fictional observation | Investigation |
|---|---|
| Single failure then success from assigned workstation | Check context; normal mistype possible |
| Six failures by service account after planned change | Check owner/change ticket for stale config |
| Unexpected workstation attempts against multiple file servers | Check authorized role and peer history; escalate suspicious pattern |
| Known server reads expected backup share | Validate scheduled role/volume |
| Unfamiliar client accesses sensitive share | Confirm permissions and change context; preserve evidence |

Do not test credential guesses, take over accounts, browse unauthorized shares or collect authentication secrets. Detection thresholds depend on baseline; reduce false positives by grouping comparable time windows and known service behavior. Protect event logs, minimize identifiers, and do not publish student or production data.

The optional fictional JSONL event log is not actual Windows EVTX or wire SMB data. Run the included summary script on it without any network operation, compare per-source counts and possible benign explanations. The script lists observations, not a verdict or automated blocking action.

References: [Windows failed logon event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625), [Microsoft network validation](https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/network-access-validation-algorithms).
