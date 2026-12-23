# Repeatable defensive investigation and validation

[Classroom index](README.md)

## Scenario
A service owner reports intermittent application connectivity. You have written permission for the specified lab or service observation point. Start with a question, not a conclusion: are attempts observed, are responses visible, and are sessions completing? Record interface, time window, direction, snap length, scope, versions and collection loss.

```bash
tcpdump --version
tcpdump -nn -r mixed.pcap 'tcp port 8080'
tcpdump -nn -r mixed.pcap 'tcp port 8080 and (tcp[tcpflags] & tcp-syn != 0)'
tcpdump -nn -r mixed.pcap 'tcp port 8080 and (tcp[tcpflags] & tcp-rst != 0)'
tcpdump -nn -r mixed.pcap 'icmp or udp'
sha256sum mixed.pcap
```
The first reports tool versions. Query the original with multiple orthogonal views; compare with the unfiltered count and record original hashes. The fixture's synthetic traffic is not an enterprise incident. Check timing, TCP sequence/ACK consistency, both directions and DNS/ICMP context if present. Match the service inventory; confirm any unusual behavior with server logs. A missing reply may reflect capture placement, asymmetric routing, incomplete capture, dropped packets or a genuine service fault. A reset is evidence of an abort, not by itself proof of malicious action.

Troubleshoot by confirming file permissions, correct path, link type, original records, correct interface for live tests, supported syntax and numeric resolution. To inspect compiler acceptance without capture, use `tcpdump -d -r mixed.pcap 'tcp port 8080'` (compiled instructions may vary). Do not treat compiler success as verified matching counts. Use `tcpdump -nn -r mixed.pcap 'tcp port 8080' | wc -l` for one-summary-line-per-frame output; do not include multi-line -A/-X or verbose output in line-count measurements. Keep an unmodified original, document filtered exports, and remove only disposable training files.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
