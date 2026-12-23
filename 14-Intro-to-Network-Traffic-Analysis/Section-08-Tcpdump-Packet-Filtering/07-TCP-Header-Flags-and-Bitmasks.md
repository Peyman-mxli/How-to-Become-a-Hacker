# TCP flags and bitmask fundamentals

[Classroom index](README.md)

A normal TCP header starts with source and destination ports, followed by sequence and acknowledgment fields. Zero-based offset 12 contains data offset and reserved bits; offset 13 (the fourteenth byte) contains the conventional 8 flags. From most to least significant: CWR=128, ECE=64, URG=32, ACK=16, PSH=8, RST=4, SYN=2, FIN=1. An AND mask tests the chosen bit without requiring all other bits to be zero.

```bash
tcpdump -nn -r mixed.pcap 'tcp[13] & 2 != 0'
tcpdump -nn -r mixed.pcap 'tcp[tcpflags] & tcp-syn != 0'
tcpdump -nn -r mixed.pcap 'tcp[tcpflags] & (tcp-syn|tcp-ack) = tcp-syn'
tcpdump -nn -r mixed.pcap 'tcp[tcpflags] & (tcp-syn|tcp-ack) = (tcp-syn|tcp-ack)'
```
The first two test any SYN, including SYN-ACK. Third tests SYN present and ACK absent (other bits allowed), fourth tests both present. Example: 0x12 (18) AND 0x02 = 0x02, so SYN-ACK matches the first expression. Exact equality `tcp[13] = 2` is stricter: additional flags cause a mismatch. Named constants are more readable than magic values. Header indexing and extension/fragment behavior depend on libpcap version and link/protocol support; classic transport byte access is IPv4-oriented. Verify on the installed version and do not assume IPv6 extension-chain traversal.

TCP SYN commonly initiates a connection; SYN-ACK commonly responds; ACK acknowledges bytes. A large number of SYNs can be failed or repeated connection attempts, normal bursts, or scanning. Track tuples and response/timeout patterns, check visibility and investigate with approved host/firewall telemetry; a SYN filter alone is not proof of attack. For the fixture, expect two SYN-bearing frames if using the Section 7 five-frame TCP flow.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
