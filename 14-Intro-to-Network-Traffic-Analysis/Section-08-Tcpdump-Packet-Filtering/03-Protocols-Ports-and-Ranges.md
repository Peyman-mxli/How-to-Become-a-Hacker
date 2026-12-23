# Protocol selection, transport ports and ranges

[Classroom index](README.md)

The IPv4 protocol field identifies the next-layer protocol: ICMP=1, TCP=6 and UDP=17; IPv6 next-header processing and extension chains require additional care. Protocol numbers are NOT byte indexes. `tcp[6]` reads a byte within a TCP header; it does not mean IP protocol 6. `ip proto 6` selects IPv4 protocol 6. `ip proto 17` selects UDP over IPv4; `udp` can also match ordinary IPv6 UDP. The Ethernet EtherType (e.g. 0x0800 for IPv4) serves a different purpose.

```bash
tcpdump -nn -r mixed.pcap 'udp'
tcpdump -nn -r mixed.pcap 'ip proto 17'
tcpdump -nn -r mixed.pcap 'tcp port 8080'
tcpdump -nn -r mixed.pcap 'tcp src port 8080'
tcpdump -nn -r mixed.pcap 'udp dst port 9000'
tcpdump -nn -r mixed.pcap 'portrange 8000-9000'
```
A numeric unqualified port matches either source or destination of supported transport headers; an explicit protocol and direction reduce ambiguity. A range is inclusive at each endpoint. In the mixed fixture, 5 frames use TCP port 8080, 2 use UDP port 9000. The server's TCP source port appears in 2 frames; the UDP destination port appears in one. Compare the results with the actual file, not assumed traffic roles. Noninitial IP fragments may not contain a transport header; a port filter cannot reconstruct reassembled conversations.

Port 53 often carries DNS over UDP or TCP; `tcp port 53` is narrower, and DNS encrypted over another service can be missed. TCP/443 commonly carries HTTPS, but QUIC/HTTP/3 can use UDP/443 and arbitrary data can use either port. A port match is not proof of application identity. An unusual high port may be a normal ephemeral client endpoint. Compare roles, inventory, direction, payload availability and baseline.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
