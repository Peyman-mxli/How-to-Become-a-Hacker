# FreeRDP / XFreeRDP — complete introductory tool guide

FreeRDP is a library and client family implementing RDP. XFreeRDP is the X11 client. A local GUI environment is needed; Pwnbox normally includes a suitable client, and WSLg may provide display support on Windows 11. No need to install an entire Linux desktop just for the client.

## Install and verify
```bash
cat /etc/os-release
command -v xfreerdp
command -v xfreerdp3
apt-cache policy freerdp3-x11 freerdp2-x11
apt-get -s install freerdp3-x11
```
cat displays distribution metadata; command -v resolves a command; apt-cache policy reports installed/candidate versions; apt-get -s simulates installation without making changes. Ubuntu Noble lists both package families; choose an available supported version, preferably 3 if compatible. After reviewing simulation:
```bash
sudo apt install freerdp3-x11
xfreerdp3 /version
xfreerdp3 /help
```
sudo elevates only the installation; apt resolves dependencies; /version reports client version and /help lists actual supported flags. If the executable is xfreerdp instead, substitute it throughout. Do not mix distribution repositories. The course command apt install xfreerdp may not resolve on Ubuntu.

## Connection examples
```bash
xfreerdp3 /u:LABUSER /v:192.0.2.10
xfreerdp3 /u:LABUSER /d:LABDOMAIN /v:192.0.2.10 /dynamic-resolution
xfreerdp3 /u:LABUSER /v:192.0.2.10 /f
```
Replace documentation-only IP with your assigned host. /u username, /d domain, /v server, /dynamic-resolution resizes negotiated desktop, /f fullscreen. /p supplies a password but avoid it because command history and process arguments can expose secrets. /clipboard enables sharing where permitted; leave off for sensitive work. Confirm local help for version-specific syntax. Verify server fingerprint via trusted lab information before accepting. Never use certificate-ignore as a routine fix.

## Practical scenario
Connect to an owned VM or assigned HTB Windows host after checking VPN/port reachability. Enter credentials interactively. Expected illustrative sequence: certificate prompt (if not already trusted), authentication, desktop window. Verify hostname inside the desktop using hostname, which prints the remote computer name when run there. Resize window and observe change; disconnect using the client controls, or sign out if session termination is required. Record only sanitized results.

## Troubleshooting
Command not found: check package/executable naming. No display: inspect WSLg or X session, use native mstsc if needed. Timeout: check route and approved firewall. Certificate mismatch: stop and verify identity. Logon failure: check domain, entitlement and known credentials, avoid repeated attempts. Legacy server negotiation: use supported settings, not insecure downgrades. Graphics stutter: compare network conditions and supported display settings.

## Cleanup and review
Close remote session. If installed solely for practice, review apt-get -s remove freerdp3-x11 before optionally removing that package; do not remove pre-existing tools. Explain /u vs /v, NLA vs TLS and why /p is risky.
References: [upstream](https://github.com/FreeRDP/FreeRDP), [CLI definitions](https://github.com/FreeRDP/FreeRDP/blob/master/client/common/cmdline.h), [Ubuntu package](https://packages.ubuntu.com/noble/freerdp3-x11).
