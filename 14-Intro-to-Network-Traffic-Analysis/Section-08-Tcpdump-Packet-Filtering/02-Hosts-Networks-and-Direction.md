# Hosts, networks and direction

[Classroom index](README.md)

## Concept
A host primitive matches a single address on either side. Direction qualifiers narrow the relationship: `src` checks the sender and `dst` the receiver. The valid classic syntax is `dst`, not `dest`. A network primitive uses a prefix, not an individual host. Example addresses here are reserved for documentation, not targets.

```bash
tcpdump -nn -r mixed.pcap 'host 192.0.2.10'
tcpdump -nn -r mixed.pcap 'src host 192.0.2.10'
tcpdump -nn -r mixed.pcap 'dst net 192.0.2.0/24'
tcpdump -nn -r mixed.pcap 'ip and net 192.0.2.0/24'
```
`-r` reads a named file; the quoted expression is a single argument. `/24` fixes 24 prefix bits, covering addresses from 192.0.2.0 through 192.0.2.255; address membership is not a claim that every address is a usable host. A network or host condition without a protocol qualifier can include ARP in supported circumstances. Use `ip` to restrict to IPv4 and `ip6` for IPv6; a layer-2 MAC filter such as `ether src 02:00:00:00:00:01` compares a different header.

Illustrative packet summaries (not observed):
```
IP 192.0.2.10.51000 > 198.51.100.8.8080: Flags [S]
IP 198.51.100.8.8080 > 192.0.2.10.51000: Flags [S.]
```
Both match the host expression; only the first matches the source expression. On the second, the server is the sender; a client/server role is not fixed to the direction of each packet. A server communicating with an unfamiliar address is a pivot for investigation, not proof of compromise.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
