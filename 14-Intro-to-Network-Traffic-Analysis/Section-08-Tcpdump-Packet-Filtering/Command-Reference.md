# Command reference

[Classroom](README.md)

All examples assume the earlier synthetic `mixed.pcap` in the local private working directory. Use `tcpdump --version` and `man pcap-filter` for your installation.

| Expression or switch | Meaning / caveat |
|---|---|
| `host A` / `src host A` / `dst host A` | Either endpoint / sender / receiver |
| `net 192.0.2.0/24` | Matching prefix on either endpoint |
| `dst net 192.0.2.0/24` | Destination within prefix |
| `tcp`, `udp`, `icmp`, `icmp6` | Distinct protocol primitives |
| `ip proto 6`, `ip proto 17` | IPv4 next-protocol number |
| `tcp port 8080` | TCP port on either side |
| `tcp src port 8080` | Only source TCP port |
| `portrange 8000-9000` | Inclusive range; either endpoint |
| `less 64`, `greater 500` | Inclusive original length comparisons |
| `len < 64`, `len > 500` | Strict comparisons; quote them |
| `and`, `or`, `not` | Intersection, inclusive union, negation |
| `tcp[tcpflags] & tcp-syn != 0` | SYN bit present, including SYN-ACK |
| `-i lo` | Select interface for live capture; visibility limited |
| `-c 10` | Stop after ten matched records |
| `-r file` / `-w file` | Read file / write raw capture |
| `-nn` / `-S` | Numeric rendering / absolute TCP sequence |
| `-v`, `-e`, `-A`, `-X`, `-q` | Decode detail / link header / ASCII / hex+ASCII / concise |
| `-s 96` | Store up to 96 bytes per packet, not length filtering |
| `-l` / `-L` | Line-buffer text / list link types (case-sensitive) |
| `-d` | Print compiled filter, not matching traffic |
| `grep -F STRING` | Match a literal line in decoded textual output |

```bash
tcpdump -nn -r mixed.pcap 'tcp and (port 8080 or port 443)'
tcpdump -nn -A -l -r mixed.pcap | grep -F 'HELLO'
```

First line combines transport and grouped alternative ports. Second prints numeric decoded text, ASCII and line buffering, then pipes stdout to a literal search. Packet capture metadata may appear on stderr. Examples are not live execution claims.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
