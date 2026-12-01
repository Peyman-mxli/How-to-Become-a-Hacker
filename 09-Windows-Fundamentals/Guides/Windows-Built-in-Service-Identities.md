# Windows built-in service identities

[Lesson](../08-Windows-Sessions.md) · [LocalSystem](https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account) · [LocalService](https://learn.microsoft.com/en-us/windows/win32/services/localservice-account) · [NetworkService](https://learn.microsoft.com/en-us/windows/win32/services/networkservice-account)

| Account | SID | Local access | Network |
|---|---|---|---|
| LocalSystem / NT AUTHORITY\SYSTEM | S-1-5-18 | Extensive | Computer credentials |
| LocalService | S-1-5-19 | Limited | Anonymous credentials |
| NetworkService | S-1-5-20 | Limited | Computer credentials |

The built-in identities need no administrator-supplied password. They are predefined identities, not three exhaustive types of non-interactive logon. NetworkService is not a domain user; machine credentials may identify a domain-joined host as EXAMPLE\LAB-PC$. Remote ACLs still determine authorization. SYSTEM is distinct from an elevated administrator; security controls and restricted tokens may constrain access. LocalService and NetworkService are preferable to SYSTEM where supported and sufficient, but actual rights depend on the service's token and configuration. Dedicated or managed accounts may be appropriate. Separate personal identities and service lifecycle; do not assign broad rights merely for convenience. No changes made.
