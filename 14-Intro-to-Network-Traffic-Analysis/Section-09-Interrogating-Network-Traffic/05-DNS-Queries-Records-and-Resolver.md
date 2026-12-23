# DNS servers, queries and resource records

[Classroom index](README.md)

## Task 5: filter DNS and establish resolver roles

```bash
tcpdump -nn -vv -r capture.pcap 'port 53'
tcpdump -nn -vv -r capture.pcap 'dst port 53'
tcpdump -nn -vv -r capture.pcap 'src port 53'
tshark -n -r capture.pcap -Y 'dns.flags.response == 0' -T fields -e frame.number -e ip.src -e ip.dst -e dns.id -e dns.qry.name -e dns.qry.type
tshark -n -r capture.pcap -Y 'dns.flags.response == 1' -T fields -e ip.src -e ip.dst -e dns.qry.name -e dns.a -e dns.aaaa -e dns.cname
```
An ordinary DNS client queries the resolver (often destination port 53) and the resolver replies (often source port 53). A DNS response bit distinguishes query from response; the same transaction ID and reversed endpoints help correlate. A resolver responding to a client might be forwarding/caching, not authoritative for that domain. Multicast DNS, encrypted DNS (DoT/DoH/DoQ), nonstandard ports and TCP fallback require separate handling.

| Record | Function |
|---|---|
| A (type 1) | IPv4 address for a named owner |
| AAAA (28) | IPv6 address |
| CNAME (5) | Alias to canonical name |
| PTR (12) | Pointer (often reverse lookup) |
| MX (15) | Mail exchanger |
| NS (2) | Name server |
| TXT (16) | Textual data |

An A record does not identify a port, location, owner identity or HTTPS certificate. Inspect all answer records; a query name may have a CNAME followed by records for its canonical target. The original training file uses reserved `portal.example`, a fictional resolver and documentation-range addresses; it has A, AAAA and CNAME examples. For actual evidence, enumerate requested names using `tshark ... | sort -u` on the query-name field alone, and distinguish queried record type from actual returned records. Check response codes and empty answers.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
