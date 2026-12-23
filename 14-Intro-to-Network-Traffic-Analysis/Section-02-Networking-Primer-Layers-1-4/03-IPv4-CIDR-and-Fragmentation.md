# IPv4 addresses, routing and fragmentation

[Class index](README.md)

IPv4 is best-effort packet delivery with 32-bit addresses. Each octet has eight bits and decimal values 0 through 255. Example 192.0.2.10 = C0 00 02 0A hex = 11000000 00000000 00000010 00001010 binary. This address is from documentation space, not a target.

CIDR notation uses prefix length: 192.0.2.10/24 belongs to 192.0.2.0/24, 256 total values, with conventional network and broadcast leaving 254 host addresses. Exceptions include point-to-point /31 and host /32. VLSM allocates differently sized aligned blocks; CIDR supports classless routing/aggregation, not extra addresses. Longest-prefix matching uses the most specific matching route; a default route is a fallback.

| IPv4 header field | Why inspect it? |
|---|---|
| Version and IHL | Identify IPv4 and header length in 32-bit words |
| Total Length | Entire IP datagram length |
| Identification, DF, MF and Fragment Offset | Fragment handling; offset in eight-octet units |
| TTL | Decremented by forwarding routers |
| Protocol | Identifies next protocol (TCP=6, UDP=17) |
| Header checksum | Integrity of IPv4 header, recomputed after TTL change |
| Source / destination | Logical endpoints; NAT may alter them |

Fragmentation example with no options: a 1500-byte IPv4 datagram (1480 payload) on a link allowing 620-byte IP datagrams can split into payloads 600, 600, 280 bytes if allowed. Offsets 0, 75, 150 and MF 1, 1, 0. If DF is set, fragmentation is not allowed; forwarding may fail and require PMTU handling. Destination reassembles IP fragments; TCP segmentation/retransmission is distinct. Nonfirst fragments may not contain transport ports.

Optional local calculation with Python: `python3 -c "import ipaddress; print(ipaddress.ip_interface('192.0.2.10/24').network)"` prints the example network; `-c` runs supplied code without a script. No network operation. In Wireshark: `ip` for IPv4, `ip.addr == 192.0.2.10` for endpoint filtering. These are display syntax, not BPF.

References: [RFC 791](https://www.rfc-editor.org/rfc/rfc791), [RFC 4632 CIDR](https://www.rfc-editor.org/rfc/rfc4632), [RFC 3021 /31](https://www.rfc-editor.org/rfc/rfc3021).
