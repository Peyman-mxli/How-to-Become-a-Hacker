# BPF protocol selection, ports and directional qualifiers

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Filtering fundamentals
BPF expressions are parsed by libpcap, not by the shell or Wireshark's display-filter engine. A quoted expression such as 'tcp port 8080' matches TCP packets with the port in either endpoint by default. Use src port 8080 versus dst port 8080 to distinguish direction. An unqualified port may apply to TCP/UDP/SCTP; it does not imply application protocol. Negation excludes the selected class; `not udp` retains other protocols (including ICMP and TCP). IPv4 ICMP and ICMPv6 are different; excluding only IPv4 ICMP leaves ICMPv6. Combine explicit protocol predicates when excluding both is appropriate. A capture-time filter restricts recorded evidence; filtering a read-only source merely narrows a working view.

## Optional exercise
```bash
tcpdump -nn -r mixed.pcap 'tcp port 8080'
tcpdump -nn -r mixed.pcap 'tcp dst port 8080'
tcpdump -nn -r mixed.pcap 'not udp'
```
Expected 5, 3, 7 records respectively, based on fixture construction. The filtered view has original bytes unchanged. Compare source/destination port direction, not just occurrence of a number in text. [Filter grammar](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)
