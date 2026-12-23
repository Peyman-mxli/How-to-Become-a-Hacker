# Filter architecture and evidence preservation

[Classroom index](README.md)

## Learning objectives
Understand where packet selection operates, distinguish decoded output from captured bytes, and use bounded collection on an authorized observation point.

A libpcap expression is compiled into a packet-matching program for the selected link type. On live capture, filtering is often performed in the kernel before packets reach userspace; implementation and offload vary. A packet that fails the live filter will not be recoverable from that capture. Offline filtering reads an existing file and selects what to decode, leaving the original intact unless a separate output is explicitly written. A Wireshark display filter is a different expression language, not interchangeable with BPF.

```bash
tcpdump -nn -r mixed.pcap 'tcp'
tcpdump -nn -r mixed.pcap -w tcp-only.pcap 'tcp'
sha256sum mixed.pcap tcp-only.pcap
```
The first command reads and prints the TCP subset. The second saves a new binary file; do not overwrite the original or write to an existing destination. The third identifies file bytes, not their semantic meaning. The fixture from Section 7 contains 5 TCP frames, 2 UDP frames and 2 ICMP frames. These are predicted results for that exact fixture, not measured live results. Use a disposable directory with restrictive permissions and only authorized traffic. A narrowly scoped capture can prevent disk overload but may exclude correlated DNS, ARP or retransmissions relevant to a later investigation.

For live practice on your own machine only, `sudo tcpdump -i lo -nn -c 10 'ip'` selects the loopback interface, disables name rendering, stops after 10 matched records and matches IPv4; interrupt with Ctrl+C if the target count never occurs. Capture visibility is determined by interface, routing, topology and permissions. Loopback does not represent the wider corporate network. For offline analysis, a readable file usually needs no elevated privileges.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
