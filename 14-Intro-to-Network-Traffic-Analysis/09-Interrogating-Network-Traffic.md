# Section 09 — Interrogating Network Traffic With Capture and Display Filters

[Module index](README.md) | [Expanded classroom](Section-09-Interrogating-Network-Traffic/README.md) | [Section 08](08-Tcpdump-Packet-Filtering.md)

## Objectives

Inspect an authorized existing PCAP to determine which endpoints provide DNS and web service, classify traffic and conversations, confirm full TCP establishment, correlate historical DNS responses, analyze decoded HTTP requests/status and evaluate server banners.

| Task | Evidence required |
|---|---|
| 1 | Read original capture without packet filter |
| 2 | Inventory transports, application candidates and ports |
| 3 | Identify client/server conversations and validate complete handshake |
| 4 | Record timestamps, historical name answers, protocol |
| 5 | DNS queries, responders, record types and answer values |
| 6 | Web requests, methods, response codes and encryption limits |
| 7 | Inspect relevant conversation in hex/ASCII and identify banner with limitations |

BPF capture-time filtering can remove evidence permanently; offline BPF and Wireshark display filters select views from retained records. Ordinary TCP establishment requires matching SYN, SYN+ACK and ACK; a reset before the final ACK is an aborted attempt, not a completed handshake. DNS A records supply IPv4 addresses; multiple records and aliases are possible. A port does not prove service identity; HTTPS usually hides application content. Banner fields are claims, not verified backend versions.

## Checkpoint

Two questions (+80 available question XP, +20 section XP). Public course discussions corroborate candidate responses but disagree about the first completed handshake; exact assessment answers stay private and actual lab capture has not been provided. Seven learner practical milestones pending (0/7 verified); no claimed acceptance. The original optional training fixture exercises these concepts independently.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
