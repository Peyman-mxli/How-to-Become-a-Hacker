# HTB Academy VPN and SSH troubleshooting on Windows/WSL2

## Practical verification — December 8, 2026

Both required responses are now established: the first from the supplied lesson and the second from the learner's actual remote hostname output. Exact assessment answers are retained privately because public publication eligibility remains unverified.

### Troubleshooting evidence

| Stage | Observation | Interpretation |
|---|---|---|
| CMD | Test-NetConnection not recognized | PowerShell cmdlet was issued in CMD |
| Windows PowerShell | TCP/22 failed; ping timed out; interface selected was Wi-Fi | SSH connectivity failed before authentication |
| Windows adapter inspection | Wi-Fi and WSL virtual Ethernet up; no recognizable OpenVPN adapter listed | VPN availability on Windows was not established |
| Ubuntu WSL2 | Only loopback and eth0 initially listed | No tunnel interface observed at that point |
| VPN configuration | Academy OpenVPN profile found in Windows Downloads | Existing configuration reused; no installation required |
| OpenVPN | Learner reported VPN connected | Connection reported, full OpenVPN log not supplied |
| Windows SSH retry | Timed out again | Windows route did not reach the assigned lab |
| Ubuntu WSL2 SSH | New ED25519 host-key prompt, then password prompt | SSH service reached from WSL |
| Host key | Learner accepted and saved key | Trust on first use; independent fingerprint verification not evidenced |
| Authentication | Remote Windows PowerShell prompt displayed | Successful login to assigned training host |
| Hostname | Learner ran hostname and provided actual result | Required practical answer verified |

### Reusable diagnostic commands

Run in Windows PowerShell:
```powershell
Test-NetConnection -ComputerName <assigned-lab-IP> -Port 22
Get-NetAdapter | Format-Table Name, InterfaceDescription, Status
wsl
```

Run in Ubuntu WSL2 (replace placeholders with the authorized lab values):
```bash
ip -br addr
find /mnt/c/Users/<Windows-user>/Downloads -type f -iname "*.ovpn" 2>/dev/null
sudo openvpn --config "<Academy-profile-path>"
```

Keep the OpenVPN terminal open. In a second Ubuntu WSL2 terminal, use the assigned Academy account and endpoint with SSH:
```bash
ssh <assigned-user>@<assigned-lab-IP>
```

Verify the host key through a trusted source when available; do not assume a first-use prompt independently proves identity. After authentication, run the following on the remote Windows host:
```powershell
hostname
```

The actual output is recorded privately. Windows and WSL can use different network routes; the observed successful connection from WSL after the failed Windows retries is consistent with the tunnel being established in WSL. Exact routing details were not independently inspected. No active scan, privilege escalation, or changes to remote accounts or services were performed. Temporary endpoints, personal paths, fingerprints and passwords are excluded from the public record.

### Assessment status

Two answers located, including one practically verified. Submission, platform acceptance, section completion and earned XP remain unconfirmed. Total available: 60 question XP plus 15 section XP. Next: submit both answers and advance to Section 7.

