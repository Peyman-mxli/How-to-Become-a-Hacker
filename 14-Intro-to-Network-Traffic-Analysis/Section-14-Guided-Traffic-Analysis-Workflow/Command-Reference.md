# Traffic-analysis workflow command reference

[Classroom](README.md)

| Display expression | Meaning |
|---|---|
| `ip.addr == 192.0.2.10` | Either IPv4 endpoint equals the synthetic host. |
| `ip.addr == 192.0.2.10 && tcp` | Host plus decoded TCP. |
| `ip.src == 192.0.2.10 && ip.dst == 192.0.2.20` | One direction. |
| `ip.addr == 192.0.2.10 && ip.addr == 192.0.2.20` | Both endpoints in one packet, either direction. |
| `tcp.port == 49172` | Either TCP endpoint is original fixture's unfamiliar port, not a real threat signature. |
| `tcp.port == 3389 || udp.port == 3389` | Conventional RDP ports, not proof of authenticated service. |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Initial TCP SYN candidate. |
| `tcp.stream eq 1` | Capture-local stream identifier; verify actual index. |
| `frame.cap_len < frame.len` | Captured frame length below reported original. |
| `tcp.analysis.retransmission` | Heuristic TCP analysis indicator. |

```bash
sha256sum workflow-demo/workflow-training.pcap
capinfos -c workflow-demo/workflow-training.pcap
tshark -r workflow-demo/workflow-training.pcap -q -z conv,tcp
tshark -r workflow-demo/workflow-training.pcap -Y 'ip.addr == 192.0.2.10 && tcp' -T fields -e frame.number -e frame.time_epoch -e ip.src -e ip.dst -e tcp.srcport -e tcp.dstport
ip -brief addr show tun0
command -v xfreerdp3
```

sha256sum calculates content digest; capinfos -c prints packet count; tshark -r reads file, -q quiet, -z conv,tcp TCP conversation statistics, -Y display filter, -T fields column format, -e field selection. ip -brief addr show tun0 reads VPN interface metadata; absence of tun0 alone is not proof VPN absent because device names vary. command -v checks executable resolution. RDP /v and /u specify privately assigned host/user; consult installed help and prompt for password, verify server identity; no certificate-ignore switches. Offline analysis typically requires file access, not admin rights.

Optional authorized Windows audit query, ordinary read-only operation within a defined time window (use the actual approved case UTC interval):

```powershell
$start = (Get-Date).AddMinutes(-15)
$end = Get-Date
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4720,4732,4624; StartTime=$start; EndTime=$end} |
    Select-Object TimeCreated, Id, RecordId, MachineName
```

Get-WinEvent reads Windows event records; FilterHashtable limits log and event IDs and time; Select-Object selects minimal metadata, not raw secrets. Security log access may require approved permissions. These IDs alone cannot establish causality; authorized analyst must inspect relevant event fields in a protected workspace, verify time zones and audit coverage. No account changes, live shell commands or log-policy changes.

## Authoritative references

- [NIST SP 800-61 Rev. 3: Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [HTB network traffic analysis overview](https://www.hackthebox.com/blog/network-traffic-analysis)
- [Wireshark capture properties](https://www.wireshark.org/docs/wsug_html_chunked/ChStatSummary.html)
- [Wireshark conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Wireshark display filter reference](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Wireshark follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Wireshark Expert Information](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvExpert.html)
- [Microsoft event 4720: account created](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4720)
- [Microsoft event 4732: security-enabled local group membership](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732)
- [Microsoft event 4624: successful logon](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624)
- [MITRE ATT&CK T1136: Create Account](https://attack.mitre.org/techniques/T1136/)
- [MITRE ATT&CK T1021.001: Remote Desktop Protocol](https://attack.mitre.org/techniques/T1021/001/)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
