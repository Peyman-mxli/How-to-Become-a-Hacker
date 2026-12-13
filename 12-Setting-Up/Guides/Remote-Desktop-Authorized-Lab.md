# Authorized remote desktop lab

## Preparation
Use an assigned HTB host or a VM you own. Record scope, authorized account and endpoint privately. No purchase is required. On Windows 11, use mstsc or enter WSL2 using wsl; confirm WSLg support if using a Linux GUI client.

## Exercises
1. Discover installed FreeRDP executable and version. Expected: executable path/version or absence. If absent, inspect package candidates before installing.
2. Check the assigned host's TCP port from the client with Test-NetConnection in PowerShell. Expected: True if reachable; false requires network diagnosis. Do not scan unrelated hosts.
3. Connect with FreeRDP using /u and /v, verify identity and enter password interactively. Expected: authorized desktop, not guaranteed.
4. Resize the window with /dynamic-resolution where supported. Observe desktop resizing without changing remote security settings.
5. Compare native mstsc with FreeRDP on the same permitted host; record usability, not unsupported performance claims.
6. Optional RustDesk support simulation with two consenting owned endpoints: temporary credentials, explicit approval, close session, disable unnecessary unattended access.
7. Record date, client version, scope, result and troubleshooting without recording live IPs, secrets or screenshots containing personal information.

## Completion checklist
- [ ] Verified executable and version
- [ ] Authorized endpoint confirmed
- [ ] Certificate identity checked
- [ ] Successful session or documented failure
- [ ] Session closed
- [ ] Evidence sanitized

Optional exercises only; no execution or HTB reward claimed.
