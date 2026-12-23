# Boolean logic and safe expression grouping

[Classroom index](README.md)

An AND expression requires every stated condition; OR is inclusive (either or both); NOT negates the following test or group. Symbol forms `&&`, `||`, `!` are recognized by BPF; quote the entire expression in the shell. Unlike familiar programming-language conventions, classic pcap-filter evaluates AND and OR with equal precedence and left association; NOT binds more tightly. Explicit parentheses make intent auditable.

```bash
tcpdump -nn -r mixed.pcap 'tcp and host 192.0.2.10'
tcpdump -nn -r mixed.pcap 'udp or icmp'
tcpdump -nn -r mixed.pcap 'not icmp'
tcpdump -nn -r mixed.pcap 'ip and not (icmp or udp)'
tcpdump -nn -r mixed.pcap 'tcp and (port 8080 or port 443)'
```
The exact nine-frame mixed fixture gives 4 for UDP-or-ICMP and 7 for not-ICMP; the latter is not equivalent to TCP, because UDP also survives. `icmp` selects ICMPv4; exclude `icmp6` separately if required. A host filter is bidirectional even when combined with AND; use `src host` to explicitly constrain senders.

| A | B | A AND B | A OR B | NOT A |
|---|---|---|---|---|
| false | false | false | false | true |
| false | true | false | true | true |
| true | false | false | true | false |
| true | true | true | true | false |

Boolean grouping example: `(tcp or udp) and port 9000` limits both transport classes to the specified port. `tcp or (udp and port 9000)` accepts all TCP independently of the port. Prefer concrete numeric addresses and explicit qualifiers to shorthand so reviews are reproducible.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
