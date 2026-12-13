# Windows 11 and WSL2 — practical remote desktop lab

Use existing Windows and WSL2; no VM purchase or new configuration is required. Only a currently assigned HTB host or owned consenting test machine may be used.

## Phase 1: inventory
In Windows PowerShell: wsl -l -v (lists distributions and WSL version). Run wsl to enter default distro. In Linux: cat /etc/os-release; command -v xfreerdp; command -v xfreerdp3; ip route. Interpret missing executable as an installation decision, not a failed lab. ip route prints routing table, not proof of target reachability. If needed follow FreeRDP chapter's conditional installation.

## Phase 2: network
In the client environment verify assigned VPN connectivity. Windows PowerShell example:
```powershell
Test-NetConnection -ComputerName 192.0.2.10 -Port 3389
```
Substitute actual authorized endpoint. ComputerName selects host; Port specifies TCP service. Example True means successful TCP handshake; False may indicate route, firewall or listener problems. Windows and WSL routes can differ.

## Phase 3: graphical access
Run mstsc from Windows and enter approved endpoint, or run FreeRDP from WSLg with /u and /v. Verify certificate and authenticate interactively. In remote PowerShell use hostname and whoami to confirm intended machine and account. Both are read-only. Compare display resize and clipboard policy; do not transfer private data. Close or sign out per lab instructions.

## Phase 4: evidence and troubleshooting
Record tool/version, target scope (redacted in public notes), network result, identity verification, session result, observed errors and cleanup. Do not claim expected output as observed. If no target is supplied, stop after inventory; no need to invent one. Optional exercises are not mandatory HTB work. No execution verified.
