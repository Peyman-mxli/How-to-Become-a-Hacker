# Command and filter reference

[Classroom](README.md)

| Command / expression | Purpose |
|---|---|
| `Test-Path "$env:ProgramFiles\Wireshark\Wireshark.exe"` | Check typical Windows installation (not proof of absence) |
| `Get-NetIPConfiguration` | Identify connected Windows adapters and addresses |
| `Get-NetAdapter` | Verify adapter name/status |
| `ip -brief address`, `ip route` | Linux addressing and route summary |
| `host 192.0.2.10` | BPF either endpoint; substitute actual authorized IP |
| `ip and host 192.0.2.10` | IPv4-only capture |
| `ip.addr == 192.0.2.10` | Wireshark IPv4 display only |
| `ipv6.addr == 2001:db8::10` | IPv6 display |
| `dns`, `http`, `tls`, `quic` | Decoded protocol selection |
| `http.request or http.response` | decoded HTTP exchanges |
| `tcp.flags.syn == 1 and tcp.flags.ack == 0` | SYN initiation candidates |
| `tcp.stream == 0` | example stream; substitute observed index |
| `tcp.analysis.retransmission` | analyzer-labeled candidate retransmissions |
| `Get-FileHash .\section11-web.pcapng -Algorithm SHA256` | Record original hash |
| `tshark -n -r training.pcap -q -z conv,tcp` | optional offline summary |
| `tshark -n -r training.pcap -Y 'http.request'` | optional offline HTTP filter |
| `python3 analyze_timeline.py training_timeline.csv` | separate fictional timing example |

In GUI: Capture > Options, select correct interface, enter BPF and time limit; Start; stop after ordinary authorized browsing; File > Save As; Statistics > Conversations; Analyze > Follow. No personal data in published evidence. Never disable HTTPS protections.

## References

- [Wireshark user guide: Capture menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseCaptureMenuSection.html)
- [Capture options and interface selection](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Capture filter syntax](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html)
- [Display filter syntax](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Microsoft Get-NetIPConfiguration](https://learn.microsoft.com/powershell/module/nettcpip/get-netipconfiguration)
- [Microsoft WSL networking](https://learn.microsoft.com/windows/wsl/networking)
- [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293.html), [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [RFC 9114 HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)
