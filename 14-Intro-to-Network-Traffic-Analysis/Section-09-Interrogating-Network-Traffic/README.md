# Section 09 classroom — Interrogating Network Traffic

[Module index](../README.md) | [Core lesson](../09-Interrogating-Network-Traffic.md) | [Section 08](../Section-08-Tcpdump-Packet-Filtering/README.md)

Original English learning resources. The seven source lab tasks require the learner's authorized PCAP; no learner execution or acceptance is claimed.

1. [Read and preserve the original capture](01-Read-and-Preserve-PCAP.md)
2. [Inventory protocols, ports and hosts](02-Protocol-Port-and-Host-Inventory.md)
3. [Distinguish attempted and completed TCP conversations](03-TCP-Conversations-and-Handshake.md)
4. [Timestamps and correlated conversation evidence](04-Timestamps-and-Conversation-Evidence.md)
5. [DNS servers, queries and resource records](05-DNS-Queries-Records-and-Resolver.md)
6. [HTTP request and response analysis](06-HTTP-HTTPS-Requests-and-Responses.md)
7. [Server identity, hex and ASCII inspection](07-Web-Server-Headers-and-Hex-ASCII.md)
8. [Professional evidence-based reporting](08-Analysis-Report-and-Troubleshooting.md)

## Resources

- [Command reference](Command-Reference.md)
- [Lab evidence worksheet](Lab-Evidence.md)
- [Eight-panel atlas](Traffic-Interrogation-Atlas.svg)
- [Offline interactive classroom](Traffic-Interrogation-Interactive.html)
- [Original training capture generator](generate_training_pcap.py)
- [Independent training capture verifier](verify_training_pcap.py)
- [Separate optional worked examples](Extra-Examples/README.md)
- [Original practice exam](Review-and-Exam/Exam.md)
- [Explained model answers](Review-and-Exam/Answer-Key.md)
- [Technical deep dives](Deep-Dives/README.md)

![Traffic analysis atlas](Traffic-Interrogation-Atlas.svg)

In a private disposable directory run `python3 generate_training_pcap.py training.pcap`, then `python3 verify_training_pcap.py training.pcap`. Free Python standard library only; no network I/O. The generator deliberately places an aborted TCP attempt before a completed handshake followed by two cleartext HTTP request/response pairs and three DNS query/response pairs. The separate fictional packet file is not the Academy lab PCAP. Exact Academy assessment answers remain private; actual evidence is pending.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
