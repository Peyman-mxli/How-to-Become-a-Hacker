# Transport semantics: TCP versus UDP

[Class index](README.md)

TCP and UDP both multiplex application communications using 16-bit ports. Connections distinguish endpoints (IP addresses, ports and protocol). Ports suggest a service but actual payload, configuration and negotiated protocol determine application behavior.

TCP offers an ordered byte stream with sequence numbers, acknowledgment, retransmission, receiver flow control and congestion control. Its checksum detects some corruption, not cryptographic integrity. An ACK means TCP accepted bytes, not that the remote application successfully executed a command. SSH typically uses TCP; encryption hides command contents in ordinary packet captures. TCP can fail on prolonged connectivity loss; applications must handle errors.

UDP has an 8-byte header: source port, destination port, length and checksum. It sends datagrams without built-in setup, reordering, retransmission or acknowledgment. An application may return a response and implement retry, timeout or reliability; DNS uses UDP and TCP. QUIC adds sophisticated streams/reliability above UDP. Real-time media may tolerate loss but may also use reliable mechanisms. Performance depends on network conditions and app behavior.

| Question | TCP | UDP |
|---|---|---|
| Data boundaries | Stream of bytes | Datagram boundaries |
| Delivery assurance | Retries and ordered delivery within working connection | Not guaranteed by UDP |
| Acknowledgment | Cumulative sequence of received bytes | Application-specific response possible |
| Example | HTTP/1.1 or SSH | UDP DNS, some media |
| Typical security caveat | SYN patterns and resets require context | Spoofable metadata and absent transport handshake require context |

Optional: compare synthetic TCP and UDP packet details. Use `tcp` or `udp` in Wireshark display bar; count both. An absent UDP response in partial capture does not prove failure, and an ACK in TCP does not prove authenticated access or application success. Contrast DNS transaction IDs to TCP sequence fields.

References: [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293), [RFC 768 UDP](https://www.rfc-editor.org/rfc/rfc768), [RFC 7766 DNS TCP](https://www.rfc-editor.org/rfc/rfc7766), [RFC 9000 QUIC](https://www.rfc-editor.org/rfc/rfc9000).
