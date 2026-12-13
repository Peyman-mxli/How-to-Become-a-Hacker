# 17 — Remote Desktop

## Objectives
Understand remote graphical administration, select a suitable client, establish an authorized connection, verify server identity and diagnose common failures.

Remote desktop transfers display updates and keyboard/mouse input between endpoints. RDP is Microsoft's remote desktop protocol; TCP 3389 is the default listener, with UDP also possible. SSH normally provides a terminal on TCP 22; it is not the same as a full desktop session. A reachable port does not prove authentication or authorization.

```mermaid
flowchart LR
 A[Linux RDP client] --> B[Authorized network or VPN]
 B --> C[Windows RDP service]
 C --> D[Authenticated desktop]
```

## FreeRDP
FreeRDP is an open-source RDP implementation. XFreeRDP is its X11 client. NLA authenticates before the full desktop session; TLS protects transport and certificates help authenticate the server. H.264 graphics compression can reduce bandwidth for supported negotiated graphics modes; low latency is not guaranteed.

The course shows sudo apt install xfreerdp -y. Debian-family package names differ. On Ubuntu check:
```bash
apt-cache policy freerdp2-x11 freerdp3-x11 xfreerdp
command -v xfreerdp
command -v xfreerdp3
```
Install only an available appropriate package, e.g. sudo apt install freerdp2-x11 on systems providing it. Pwnbox may already have a client. Check version and help before using flags.

```bash
xfreerdp /version
xfreerdp /help
xfreerdp /u:LABUSER /v:192.0.2.10 /dynamic-resolution
```
192.0.2.10 is a documentation-only address: substitute an assigned authorized lab address. /u specifies username, /v server, /p password, /d domain, /f full screen, /dynamic-resolution resize support, /clipboard clipboard redirection. Use the installed executable name. Prefer the interactive password prompt to command-line passwords, which may leak through history or process inspection. Verify the certificate fingerprint through a trusted channel before accepting; do not blindly disable validation. Clipboard sharing is optional and can expose sensitive data.

## RDesktop
An older lightweight open-source RDP client with more limited modern NLA/TLS interoperability. Prefer FreeRDP for contemporary servers; never weaken server security to accommodate a legacy client.
```bash
sudo apt install rdesktop
rdesktop -u LABUSER -d LABDOMAIN 192.0.2.10
```
-u username, -d domain (omit for appropriate local account), -p password (avoid inline secrets), -f full screen, -g geometry. The final positional argument is the server address. Inspect local help for supported authentication and options.

## RustDesk
An open-source remote-support application, not an ordinary RDP client. Its usual workflow uses a peer ID and temporary password or approval, with direct or relayed connections. Both endpoints need compatible software. Unattended access is also possible if explicitly configured; the course's implication that the remote user must always be present is not universal.

Download a compatible package from the official site; verify provenance and architecture. The course's 1.3.9 filename is historical:
```bash
cd ~/Downloads
ls -l rustdesk*.deb
sudo apt install ./rustdesk-1.3.9-x86_64.deb
rustdesk
```
Replace the filename with the actual verified download. On WSL2, GUI support and desktop capture differ from a native Linux desktop; use native Windows RustDesk for ordinary support if appropriate. Wayland capture/input permissions and Windows UAC can restrict functionality.

Workflow: obtain consent, launch both clients, communicate remote ID securely, enter it on the controller, authenticate using the temporary password or approval, verify the displayed session, perform only agreed work, then disconnect. Do not publish IDs or passwords. Self-hosting can provide control over rendezvous/relay infrastructure but introduces patching, key management and operational responsibilities.

RustDesk supports encrypted sessions using NaCl-based cryptography, file transfer, clipboard, multiple monitors, recording, chat and TCP tunneling. Availability depends on platform/configuration. Encryption does not establish authorization; disable unnecessary features, protect server keys and obtain consent for recording.

## Comparison
| Client | Protocol | Interface | Best fit |
|---|---|---|---|
| FreeRDP | RDP | CLI launching GUI | Authorized Windows RDP labs |
| RDesktop | RDP | CLI launching GUI | Legacy compatibility |
| RustDesk | Independent remote-support protocol | GUI | Consensual support, direct/relay or self-hosted |

## Windows and WSL2 practical workflow
On the authorized Windows host check listener reachability locally:
```powershell
Test-NetConnection -ComputerName localhost -Port 3389
Get-Service TermService
Get-NetTCPConnection -LocalPort 3389 -State Listen -ErrorAction SilentlyContinue
```
A True TCP result means transport succeeded, not login. A running service alone does not guarantee a listener. Windows Home generally cannot host Microsoft's built-in RDP sessions; a supported edition, enabled service, authorized account and firewall policy are required. From the Windows client, run mstsc and enter the assigned lab host. From Ubuntu WSL2 use FreeRDP with WSLg if available. Check VPN connectivity from the environment actually running the client; Windows and WSL routes can differ.

## Security
Restrict access to VPN or approved RD Gateway, avoid exposing TCP 3389 publicly, enforce NLA, patch hosts, use unique credentials and MFA where supported by the access architecture, limit account privileges and redirection, log sessions and review Security event 4624 (logon type 10 commonly indicates remote interactive logon) and 4625 failures with context. Disconnect or sign out according to policy; disconnect can leave applications running. Never use a remote-support tool to bypass authorization or organizational policy.

## Troubleshooting
Timeout: verify assigned endpoint, VPN, route, firewall and service. Refused: check listener and destination. Certificate warning: verify host identity. Authentication failure: check domain/local account format, password, entitlement and NLA compatibility; avoid repeated guesses. Blank desktop: check session state, graphics negotiation and WSLg availability. RustDesk connection failure: verify both endpoints online, ID, permissions and relay configuration. No clipboard: check both policies. UAC/Wayland restrictions are not necessarily defects.

## Review questions
1. What is RDP's default port? TCP 3389 (UDP may also be used).
2. What does NLA do? Authenticates before a full desktop session.
3. Why prefer FreeRDP to RDesktop? Better modern protocol compatibility.
4. Does RustDesk require Windows RDP? No.
5. Does an open port prove login success? No.
6. Why avoid inline passwords? History/process exposure.
7. Can RustDesk support unattended access? Yes, if authorized and configured.

## References and supplemental resources
- [FreeRDP](https://www.freerdp.com/) and [upstream repository](https://github.com/FreeRDP/FreeRDP)
- [rdesktop](https://www.rdesktop.org/)
- [RustDesk](https://rustdesk.com/) and [documentation](https://rustdesk.com/docs/en/)
- [Microsoft Remote Desktop](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/)
- [Command reference](Tools/17-Remote-Desktop-Commands.md)
- [Practical guide](Guides/Remote-Desktop-Authorized-Lab.md)
- [Security guide](Guides/Remote-Desktop-Security-and-Troubleshooting.md)

Source: learner-supplied HTB Section 17. Original notes, not a reproduction of course screenshots. No mandatory question or graded practical shown; +10 displayed, earned XP unverified. Examples not executed. Official links supplied for further reading, not a current release audit.

## Expanded learning library
[Five standalone chapters](Section-17-Remote-Desktop/README.md) · [Eight-panel visual atlas](Assets/17-Remote-Desktop.svg) · [Three offline interactive views](Assets/17-Remote-Desktop-Interactive.html)
