# Diagnose slow browsing without overclaiming

[Classroom index](README.md)

Measure a short timeline: browser navigation start, DNS request/response (if visible), TCP SYN and establishment, TLS handshake where observable, first request and first response, then delivery. A long DNS response time may indicate resolver/network delay or capture limits; SYN retransmissions can signal loss/filtering or missing visibility; a large application response gap can reflect server work, queuing, network or browser reuse. TCP ACK RTT estimates path latency for selected segments, not entire page load. Use statistics (I/O graphs, Conversations, TCP Stream Graphs as appropriate) and compare baseline across repeated controlled samples. Browser DevTools Network timing (no secrets exported), host resource/service logs and authorized network logs can corroborate. Do not assume a site is malicious or machine infected based only on connection counts.

In Wireshark search `tcp.analysis.retransmission or tcp.analysis.fast_retransmission`, and `tcp.analysis.duplicate_ack` or `tcp.analysis.zero_window` to investigate possible signals. These are dissector heuristics, can be affected by capture location, loss, asymmetric visibility, offloads and ordering. Timestamp differences are observations, not proof of causal bottleneck. QUIC/TLS encryption hides some internals. Create an evidence record: time/frame, observation, possible causes, limits, next test. If evidence shows no unusual timing, state no anomaly identified in this limited sample, not all systems healthy. The separate fictional timeline exercise uses explicit timing stages, not actual captured traffic.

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
