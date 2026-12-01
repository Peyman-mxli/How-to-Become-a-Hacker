# Windows logon sessions and desktop sessions

[Lesson](../08-Windows-Sessions.md) · [Microsoft Event 4624](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624) · [Logon types](https://learn.microsoft.com/en-us/windows-server/identity/securing-privileged-access/reference-tools-logon-types)

Authentication establishes an identity context; access tokens identify users, groups and privileges for authorization. Logon ID (LUID), desktop session ID and PID are different identifiers. A secondary logon may use the same desktop. Modern Windows isolates services in Session 0 from interactive sessions. RDP disconnect can leave applications running; logoff ends user session subject to policy and application behavior.

Typical logon types: 2 interactive console/ordinary secondary logon; 3 network (SMB); 4 batch (scheduled task); 5 service; 7 unlock; 8 NetworkCleartext (credential handling at authentication package, not necessarily plaintext on network); 9 NewCredentials (same local identity, new outbound credentials); 10 remote interactive (RDP); 11 cached interactive; 12 cached remote interactive; 13 cached unlock; 0 system. Exact behavior depends on method/configuration. Non-interactive logons may use ordinary or managed identities, not only built-in service accounts.

Events 4624 success, 4625 failure, 4634 logoff, 4647 user-initiated logoff, 4648 explicit credentials, 4778 reconnect, 4779 disconnect. Correlate local logon ID, time and account, subject to audit policy and retention. Never infer privilege or compromise from type alone. No actual logon or log collection performed.
