# Read-only session and logon inventory

[Lesson](../08-Windows-Sessions.md) · [query user](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/query-user) · [query session](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/query-session)

~~~cmd
whoami
whoami /user
whoami /groups
whoami /priv
whoami /all
query user
query session
runas /?
eventvwr.msc
~~~
whoami inspects current process token. query user lists interactive desktop users; query session shows session IDs and states. These are not exhaustive authentication session inventories. runas /? only displays help. Optional source illustration uses existing authorized account: runas /user:.\DemoUser "cmd.exe"; prompts for credentials, not automatic elevation or separate desktop. No creation needed.

~~~powershell
Get-Process | Select-Object -First 10 Id,ProcessName,SessionId
Get-CimInstance Win32_LogonSession | Select-Object LogonId,LogonType,StartTime
Get-CimInstance Win32_Service | Select-Object Name,StartName,State,ProcessId
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4624,4625;StartTime=(Get-Date).AddHours(-1)} -MaxEvents 20
~~~
SessionId (desktop) differs from LogonId (authentication). PID identifies process, can be reused. Audit queries require access and configured policy. FilterHashtable selects events; MaxEvents limits. Inspect XML named fields when parsing logs, not positional message text. Protect account names and source addresses. No commands executed or installations performed.
