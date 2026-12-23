# Packet-length filters and capture limits

[Classroom index](README.md)

Packet length usually means the length reported to libpcap for that link type, not the TCP application payload length printed by tcpdump. A 54-byte Ethernet/IPv4/TCP record (14+20+20 with no options) can carry no payload; VLAN tags, encapsulation, link type, padding, FCS handling and offload change observed boundaries.

```bash
tcpdump -nn -r mixed.pcap 'less 64'
tcpdump -nn -r mixed.pcap 'greater 500'
tcpdump -nn -r mixed.pcap 'len < 64'
tcpdump -nn -r mixed.pcap 'len > 500'
```
`less 64` includes exactly 64 bytes; `greater 500` includes exactly 500. Explicit comparisons above are strict. The parser's equal-inclusive definitions take precedence over informal English shorthand. Quote operators to prevent shell redirection. Snap length `-s` limits stored bytes per record, not the original packet length; a truncated packet might not contain the information required for later decoding. A record can report original length 1200 but store only 96 bytes. `-c` bounds count, while `-q` only changes display.

A size condition may help identify candidate bulk-transfer packets, but small control packets, segmented application messages and encrypted traffic defeat simple size-based inference. Large frames can be benign backups, MTU-dependent data or offload artifacts. Compare the original length and captured length, review completeness and correlate the full stream. Never infer a file transfer from length alone.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
