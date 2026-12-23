# Task 5 — conversations, protocols and cleartext

[Classroom index](README.md)

Open the saved file read-only as a normal user. Start without display filters and examine Protocol Hierarchy, Endpoints and Conversations through Statistics. Use the TCP tab to identify endpoint pairs and flows, not just the number of packets. Filter `tcp.flags.syn == 1 and tcp.flags.ack == 0` to view initial attempts; inspect SYN-ACK and matching final ACK to prove establishment, and retransmissions/resets to avoid overcounting. A TCP stream index is assigned by Wireshark for that file; `tcp.stream == N` with observed integer selects a conversation. Analyze > Follow > TCP Stream shows reassembled data on supported streams and applies a display filter; close and clear or restore prior filter. TCP source/destination ports and tuple identify flow direction. Multiple HTTP requests can share one connection; H2 and H3 multiplex streams. QUIC uses UDP and connection IDs, so count UDP conversations as endpoints, not guaranteed application sessions. A site may use CDNs, subresources, redirects and parallel connections; no single count proves compromise.

| Display filter | Evidence |
|---|---|
| `dns` | decoded conventional DNS; not encrypted DoH/DoT data |
| `http.request or http.response` | decoded classic HTTP messages |
| `http2` | decoded H2 when visible |
| `tls` | TLS records/handshake where decoded |
| `quic` / `http3` | QUIC and decoded H3 where visible |
| `tcp.stream == 0` | example stream index only; replace with observed |
| `tcp.flags.syn == 1 and tcp.flags.ack == 0` | SYN initiation candidates |
| `tcp.analysis.retransmission` | analyzer-labeled suspected retransmissions |

TLS typically hides HTTP application data without authorized keys. DNS query names may be visible for traditional DNS; TLS SNI may be visible unless absent/encrypted. HTTP plaintext can expose method, path, host, status and body; do not publish personal or credential content. Compare the source's expectations with actual observations. Do not assert that Pepsi uses a given protocol or Apache yields cleartext today without observed evidence.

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
