# Length boundaries and payload length

[Examples index](../README.md)

Prerequisite: generate mixed.pcap using the Section 7 original offline tool.

```bash
tcpdump -nn -r mixed.pcap 'less 54' | wc -l
tcpdump -nn -r mixed.pcap 'len < 54' | wc -l
tcpdump -nn -r mixed.pcap 'greater 54' | wc -l
tcpdump -nn -r mixed.pcap 'len > 54' | wc -l
```
Expected: 8, 4, 5, 1. Four TCP frames have 54-byte Ethernet records, one has 59 (five payload bytes); two ICMP and two UDP frames have 46. The synthetic records deliberately omit physical Ethernet minimum padding and FCS; these stored lengths are not physical wire-frame sizes. Equality belongs to both named boundary primitives. The representative `length 5` printed for the HELLO TCP segment refers to TCP payload, not the full stored record. No capture truncation in this fixture.
