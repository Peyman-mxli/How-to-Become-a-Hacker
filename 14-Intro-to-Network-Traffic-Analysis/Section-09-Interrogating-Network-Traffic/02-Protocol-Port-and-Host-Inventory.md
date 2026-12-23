# Inventory protocols, ports and hosts

[Classroom index](README.md)

## Task 2: classify traffic before narrowing scope

```bash
tcpdump -nn -r capture.pcap 'tcp'
tcpdump -nn -r capture.pcap 'udp'
tcpdump -nn -r capture.pcap 'port 53'
tcpdump -nn -r capture.pcap 'tcp and (port 80 or port 443)'
tshark -n -r capture.pcap -q -z io,phs
tshark -n -r capture.pcap -q -z endpoints,ip -z conv,tcp -z conv,udp
```
TCP and UDP indicate the transport; port numbers give candidates for application services, not confirmation. DNS often uses UDP or TCP 53; HTTP/1.x may use TCP/80; HTTPS often TCP/443, HTTP/3 commonly UDP/443. UDP on high ports can be ordinary application traffic. Inspect the actual decoder and roles, not just source port. Include IPv6 and ARP if present; `endpoints,ip` covers IPv4, not IPv6. Use `endpoints,ipv6` when applicable. TShark -q suppresses normal packet summaries and -z requests statistics. TCP conversations are grouped endpoints, not necessarily proof of a connection that completed. One IP can participate in many conversations.

The training fixture contains IPv4 TCP web traffic plus UDP DNS and no HTTPS; expected 3 DNS messages pairs (six UDP packets) and two TCP tuples (one reset before establishment, one complete exchange). The capture generator intentionally does not represent real corporate diversity. Distinguish protocol number (TCP=6, UDP=17) from service port (80/443/53). For actual course traffic, fill the evidence worksheet with packet counts, endpoint pairs, transport and observed application type. Never do a fresh DNS lookup to answer what a historical capture contained.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
