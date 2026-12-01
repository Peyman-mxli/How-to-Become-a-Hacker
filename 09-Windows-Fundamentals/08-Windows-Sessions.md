# 08 — Windows Sessions

Module 09 | Section 8/15 | December 1, 2026 | No mandatory questions in supplied text.

[Module index](README.md) · [Session architecture](Guides/Windows-Logon-Sessions.md) · [Built-in identities](Guides/Windows-Built-in-Service-Identities.md) · [Commands](Tools/10-Session-and-Logon-Auditing.md) · [Offline explorer](Assets/08-Sessions-Interactive.html)

## Mandatory homework

No questions supplied. No additional installation, account creation, target connection or actual command execution is necessary.

## Source concepts: interactive and non-interactive logons

The supplied lesson introduces local interactive sign-in to a local or domain system, secondary logon through runas, and Remote Desktop. It contrasts these with built-in LocalSystem, LocalService and NetworkService identities commonly used for automated service startup and scheduled operations without human interaction or a supplied password.

![Original framed session diagrams](Assets/08-Sessions.svg)

Technical expansion: a logon session is an authenticated security context, not necessarily an interactive desktop session. Authentication verifies identity; authorization checks requested rights against applicable security information. An access token carries user/group SIDs and privileges. Windows can have multiple logon sessions inside a single desktop session. A process has an access token and session ID; logon ID (LUID), desktop/session ID and PID are separate identifiers. Session IDs and PIDs can be reused, and logon IDs are locally meaningful across a boot. Interactive sign-in may use a password, PIN, smart card or another supported method. Non-interactive logons are not limited to three accounts and may use credentials for ordinary, domain or managed identities. The three listed built-in service identities do not require administrators to supply an account password.

| Scenario | Typical Windows logon type | Interactive desktop? |
|---|---|---|
| Local console sign-in | 2 Interactive | Yes |
| RDP | 10 RemoteInteractive | Yes |
| Ordinary secondary logon | 2 Interactive (depending on method) | Usually existing desktop |
| SMB resource access | 3 Network | No |
| Scheduled batch task | 4 Batch | Generally no |
| Service startup | 5 Service | Generally no |

A task or service may use a different logon context depending on its configuration; examples are typical, not guaranteed. Since Windows Vista, Session 0 is isolated from interactive users and commonly hosts services; interactive desktop sessions normally use other session IDs. Session 0 is not Event 4624 logon type 0. RDP disconnection need not log off the user; the session and applications may remain until logoff or policy timeout.

## Secondary logon (runas)

~~~cmd
runas /?
runas /user:.\DemoUser "cmd.exe"
~~~
Example only: assumes an existing authorized test identity. /user specifies the identity; .\ denotes local computer; cmd.exe is the application. Windows requests credentials. This creates an alternative process security context, not automatic elevation, and need not create a separate desktop. Do not use real passwords in command history or create accounts merely for the lesson.

## Three built-in service identities

| Identity | Well-known SID | Local privileges | Network identity |
|---|---|---|---|
| NT AUTHORITY\SYSTEM (LocalSystem) | S-1-5-18 | Extensive | Computer credentials where supported |
| NT AUTHORITY\LocalService | S-1-5-19 | Limited | Anonymous credentials |
| NT AUTHORITY\NetworkService | S-1-5-20 | Limited | Computer credentials where supported |

LocalSystem is a highly privileged predefined local service identity, distinct from an elevated administrator and not omnipotent over every object. Service token restrictions, protected processes and security policy can still constrain operations. LocalService and NetworkService have limited local privileges; their outbound authentication identities differ. NetworkService is not a standard domain user; it can present the host's computer credentials to remote servers. On a domain-joined LAB-PC in example domain EXAMPLE, machine identity could appear as EXAMPLE\LAB-PC$. Authorization at remote resource still applies. LocalService normally presents anonymous credentials, not automatic authenticated access. Do not equate anonymous network credentials with a blank password login. These accounts have no administrator-supplied password; other service accounts can use managed credentials or configured credentials. LocalSystem is not the only account used at startup. Choose service identity according to required access, support and lifecycle. See Section 7 for service-object ACLs, Registry and NTFS separation.

## Original supplemental material: Windows logon types

Windows Security event 4624 records successful logons when auditing is configured. Event 4625 records failures. Logon type identifies context, not privilege or proof of compromise.

| Type | Name | Typical meaning |
|---|---|---|
| 0 | System | System startup context |
| 2 | Interactive | Local sign-in |
| 3 | Network | Access to a remote resource |
| 4 | Batch | Non-interactive task |
| 5 | Service | Service logon |
| 7 | Unlock | Unlock existing workstation |
| 8 | NetworkCleartext | Credentials supplied to authentication package in clear form; does not prove plaintext transmission |
| 9 | NewCredentials | New network credentials while local identity remains the same |
| 10 | RemoteInteractive | RDP / terminal services |
| 11 | CachedInteractive | Sign-in using cached domain information |
| 12 | CachedRemoteInteractive | Remote-interactive variant used for auditing |
| 13 | CachedUnlock | Cached unlock |

Reference: [Microsoft Event 4624](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624) and [SECURITY_LOGON_TYPE](https://learn.microsoft.com/en-us/windows/win32/api/ntsecapi/ne-ntsecapi-security_logon_type). Exact event availability depends on OS and authentication implementation.

## Read-only session and identity inventory

~~~cmd
whoami
whoami /user
whoami /groups
whoami /priv
whoami /all
query user
query session
~~~
whoami inspects the current process identity/token, not every logged-on user. /user shows SID, /groups group memberships, /priv privileges, /all combined token information. query user shows interactive/remote desktop user sessions (name, ID, state, idle, logon time); query session lists session names, users, IDs and states, including applicable listener/system entries. Other session visibility depends on rights and platform. Neither tool lists all LSA logon sessions.

~~~powershell
Get-Process | Select-Object -First 10 Id,ProcessName,SessionId
Get-CimInstance Win32_LogonSession | Select-Object LogonId,LogonType,StartTime
Get-CimInstance Win32_Service | Select-Object Name,StartName,State,ProcessId
~~~
Get-Process SessionId is desktop/session ID, Win32_LogonSession LogonId is authentication identifier. Do not join these different identifiers. Service StartName shows configured account and may differ from runtime observations. Commands are examples and no live output is claimed.

## Event Viewer and auditing

Open eventvwr.msc > Windows Logs > Security. Useful events: 4624 successful logon, 4625 failed, 4634 logon session ended, 4647 user-initiated logoff, 4648 explicit credentials, 4778 session reconnect, 4779 session disconnect. Events depend on policy, retention and privileges. A failed logon is not automatically an attack; normal users may mistype passwords. Correlate local logon ID within a boot, timestamp, account, logon type and source fields when available.

~~~powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id = 4624,4625
    StartTime = (Get-Date).AddHours(-1)
} -MaxEvents 20
~~~
Read-only query, suitable rights required. FilterHashtable selects log, IDs and time; MaxEvents limits results. For structured event fields, use event XML rather than fixed message offsets:
~~~powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4624} -MaxEvents 5 |
    ForEach-Object {
        $xml = [xml]$_.ToXml()
        $fields = @{}
        foreach ($item in $xml.Event.EventData.Data) {
            $fields[$item.Name] = $item.'#text'
        }
        [pscustomobject]@{
            Time = $_.TimeCreated
            User = $fields.TargetUserName
            Type = $fields.LogonType
            LogonId = $fields.TargetLogonId
        }
    }
~~~
No logs queried; outputs may contain personal information. Do not publish raw real logs or identifiers. Do not change auditing or attempt credential access for this lesson.

## Defensive application

For hypothetical UniTrack and ProTrack-MX deployments, keep service accounts independent of personal users, use least privilege, separate human sign-in and service identities, audit unusual logon contexts, and distinguish OS logon sessions from web application sessions. Flask session cookies and Supabase Auth sessions are application-layer mechanisms, not Windows logon IDs. No actual project changes or audits.

## Official references

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [LocalSystem](https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account), [LocalService](https://learn.microsoft.com/en-us/windows/win32/services/localservice-account), [NetworkService](https://learn.microsoft.com/en-us/windows/win32/services/networkservice-account)
- [Service user accounts](https://learn.microsoft.com/en-us/windows/win32/services/service-user-accounts)
- [Event 4624](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624) · [Event 4625](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4625) · [Audit logon](https://learn.microsoft.com/windows/security/threat-protection/auditing/audit-logon)
- [Administrative tools and logon types](https://learn.microsoft.com/en-us/windows-server/identity/securing-privileged-access/reference-tools-logon-types)
- [query user](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/query-user) · [query session](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/query-session)

## Questions and Answers

No mandatory or optional questions were supplied in Section 8. Study documentation complete; platform completion is a separate learner action. No live commands, account creation, installation or earned XP claimed. Next: Mark Complete & Next, Section 9.
