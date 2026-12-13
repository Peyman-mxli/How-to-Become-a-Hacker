# Remote Desktop command reference

| Command | Purpose |
|---|---|
| `command -v xfreerdp` | Locate executable on PATH |
| `apt-cache policy freerdp2-x11 freerdp3-x11 xfreerdp` | Inspect package candidates |
| `xfreerdp /version` | Installed version |
| `xfreerdp /help` | Supported options |
| `xfreerdp /u:LABUSER /v:192.0.2.10` | Authorized RDP example, interactive password |
| `rdesktop -u LABUSER 192.0.2.10` | Legacy client example |
| `mstsc` | Launch Windows native RDP client |
| `Test-NetConnection -ComputerName localhost -Port 3389` | Local Windows TCP test |
| `Get-Service TermService` | Check RDP service |
| `Get-NetTCPConnection -LocalPort 3389 -State Listen` | Inspect local listener |
| `ip route` | Inspect Linux routes |
| `ls -l rustdesk*.deb` | Identify downloaded package |
| `dpkg --print-architecture` | Check package architecture |

Documentation addresses are placeholders. Do not expose credentials in arguments, logs or screenshots. Package names and flags vary by version. No commands executed.
