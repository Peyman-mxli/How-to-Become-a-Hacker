# RDP clients and secure remote administration

RDP connects a client to an authorized remote desktop, typically on TCP 3389 with optional UDP transport. A VPN provides reachability, not desktop authentication. The host must permit RDP, allow the user and have reachable firewall rules. NLA authenticates before a full desktop. Do not publicly expose RDP or disable certificate verification.

## Windows: built-in client

Win+R, type mstsc.exe, enter the assigned host and authenticate using the lab panel. Open PowerShell inside that desktop. No installation or inbound RDP setting on your own PC needed. Windows Home can be a client. If WSL VPN routing does not reach Windows, use the approved Windows VPN or Pwnbox.

## Linux

```bash
command -v xfreerdp xfreerdp3
xfreerdp /help
xfreerdp /v:<targetIp> /u:<username>
```

Use installed client version and replace placeholders. /v target; /u user; /p password (avoid plaintext in shell history); /drive:<name>,<path> redirects a local directory (only with approval). Prefer interactive authentication. Other clients: Remmina, rdesktop. Official resources: [FreeRDP](https://github.com/FreeRDP/FreeRDP), [options](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface), [Remmina](https://remmina.org/), [rdesktop](https://www.rdesktop.org/), [Microsoft RDP](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access).

## Troubleshooting and protection

Check lab spawn, correct VPN route, target address and authorized credentials, then server identity. Use a gateway or VPN, restricted firewall, MFA where available, least privilege and audit logs. Saved .rdp files contain connection settings and may reveal host/user metadata; credentials may be stored separately. Never publish them or redirect sensitive folders. Disconnect and clean up after use. No live connection performed in this guide.

[Back to lesson](../01-Introduction-to-Windows.md)
