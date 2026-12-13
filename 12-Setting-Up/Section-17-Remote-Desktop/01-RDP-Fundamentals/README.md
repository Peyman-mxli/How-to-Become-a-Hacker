# RDP fundamentals

## Mechanism
RDP carries graphical output, keyboard/mouse input and optional virtual channels over a negotiated network session. A client renders the remote screen locally while applications run on the server. TCP 3389 is typical; UDP may improve supported sessions. SSH generally presents a shell instead. Remote assistance can share an existing desktop, whereas RDP session behavior depends on Windows edition and server policy.

```mermaid
flowchart LR
 Client --> VPN[Approved network]
 VPN --> Listener[TCP listener]
 Listener --> TLS[Server identity and TLS]
 TLS --> NLA[Early authentication]
 NLA --> Rights[Logon rights]
 Rights --> Desktop
```

TLS protects transport; verify certificate identity. NLA uses authentication before a full graphical session, commonly through CredSSP. Encryption, authentication and authorization are distinct. H.264 compresses graphics when negotiated, reducing traffic for some workloads; bandwidth and latency are not interchangeable. Redirection channels carry clipboard, audio, printers or drives if permitted.

## Read-only practice
On your own Windows host:
```powershell
Get-Service TermService
Get-NetTCPConnection -LocalPort 3389 -State Listen -ErrorAction SilentlyContinue
Test-NetConnection localhost -Port 3389
```
Get-Service queries service state; TermService is the service name. Get-NetTCPConnection filters sockets by local port and listening state; ErrorAction suppresses nonterminating errors for that query. Test-NetConnection attempts TCP to localhost on the chosen port. Illustrative result: TcpTestSucceeded : True. This confirms TCP reachability, not authorization. A stopped service or missing listener can be normal if RDP is disabled. Do not enable it merely to pass this exercise.

## Professional example
Support staff need to diagnose a business application in an approved workstation. They use an approved gateway, named account, verified identity and restricted clipboard, document changes and sign out when finished. A security analyst correlates Security events 4624/4625 with TerminalServices logs and known access windows. Logon type 10 indicates remote interactive logon; context matters.

## Review
Why is open TCP not enough? Authentication and rights still apply. Why restrict redirection? It introduces extra data paths. Why prefer private access? It reduces public exposure. Reference: https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/
