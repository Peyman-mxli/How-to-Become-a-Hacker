# Link-layer headers and byte inspection

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Mechanism
For Ethernet, a basic header contains destination MAC (6 bytes), source MAC (6), EtherType (2). An IPv4 header commonly starts 45 (version 4, 5 words = 20 bytes); protocol value 06 is TCP, 11 hexadecimal is UDP. VLAN tags, IP options, IPv6 and cooked capture change offsets. Link-layer addresses identify adjacent link participants, not necessarily end-to-end network peers.

## Commands
```bash
tcpdump -e -nn -r training.pcap
tcpdump -X -nn -r training.pcap
tcpdump -XX -nn -r training.pcap
```
-e prints a decoded link-layer header; -X prints hex and printable ASCII after the link-layer header; -XX includes the link-layer bytes. Both show offsets in hex; nonprintable ASCII often appears as dots. The options affect presentation, not original packet bytes. Do not assume ciphertext becomes readable by switching to hex. Avoid extracting real credentials or sensitive payloads.

## Original example
Hex 48 45 4c 4c 4f decodes to HELLO. A sequence 45 00 at the IP offset indicates IPv4 with 20-byte base header. In the generated fixture, frame 4 has the inert payload HELLO. Compare the -X and -XX offsets and check the ASCII column. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
