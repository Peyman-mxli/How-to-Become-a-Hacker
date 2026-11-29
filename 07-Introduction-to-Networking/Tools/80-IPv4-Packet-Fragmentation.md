# IPv4 packet structure and fragmentation
## IPv4 packet anatomy
IP at OSI Layer 3 encapsulates payload; envelope analogy: header provides source/destination and forwarding information, payload is transported protocol data, not necessarily application plaintext. Header does not ordinarily contain full route instructions. IPv4 fields (RFC 791 with updates):
| Field | Bits | Purpose |
|---|---:|---|
| Version | 4 | 4 for IPv4 |
| IHL | 4 | Header length in 32-bit words; 5–15 = 20–60 bytes |
| DSCP | 6 | Traffic class marking; not guaranteed priority |
| ECN | 2 | Explicit Congestion Notification |
| Total Length | 16 | Header plus payload, bytes, max 65535 |
| Identification | 16 | Fragment reassembly identifier |
| Flags | 3 | Reserved, DF (Don't Fragment), MF (More Fragments) |
| Fragment Offset | 13 | Payload offset in 8-byte units |
| TTL | 8 | Forwarding lifetime; normally decremented by at least one per router |
| Protocol | 8 | Upper-layer protocol number (ICMP 1, TCP 6, UDP 17) |
| Header checksum | 16 | Error detection over header only, updated when header changes |
| Source | 32 | IPv4 source |
| Destination | 32 | IPv4 destination |
| Options + padding | 0–320 | Optional fields, pad header to multiple of 4 bytes |
Class of Service / historical ToS byte now DSCP+ECN. TTL does not measure elapsed seconds in ordinary forwarding. IP checksum does not validate payload and cannot authenticate sender. IPv6 has a 40-byte base header, Hop Limit and Next Header, no base header checksum or IPv4-style IHL; optional extension headers, source-only fragmentation.
```text
0                   8                  16                 31
[Version| IHL][DSCP|ECN][        Total Length             ]
[Identification         ][Flags| Fragment Offset        ]
[TTL        ][Protocol  ][Header Checksum                ]
[                     Source IPv4                        ]
[                   Destination IPv4                     ]
[              Options + padding if present              ]
[                        Payload                         ]
```
Worked example IHL=5, Total Length=100 -> header 20 B, payload 80 B. With TCP 20 B no options, app data 60 B; UDP 8 B, app data 72 B assuming normal payload.
### Fragmentation and MTU
MTU is maximum network-layer packet size for link. IPv4 can be fragmented by source or router if permitted (DF=0); DF=1 and too large generally drop with ICMP fragmentation needed, if generated/delivered. IPv6 routers do not fragment; source may use Fragment extension header after ICMPv6 Packet Too Big. Prefer PMTU discovery and appropriately sized packets; fragmentation is fragile (RFC 8900). TCP MSS is maximum TCP payload in segment under relevant constraints, not MTU: 1500 - 20 IPv4 - 20 TCP = 1460 B with base headers; options/tunnels may reduce. UDP application payload budget 1500 - 20 - 8 = 1472 B with same assumptions.
Illustrative IPv4 packet with 20-byte header and 4000-byte IP payload, MTU 1500, DF=0: maximum aligned fragment payload floor((1500-20)/8)*8=1480. Fragment 1 payload 1480, offset 0, MF=1, total 1500; fragment 2 payload 1480, offset 185, MF=1, total 1500; fragment 3 payload 1040, offset 370, MF=0, total 1060. Same ID for fragments of this original datagram. Destination reassembles; missing fragment prevents complete reassembly. Nonfinal fragment payload multiple of eight. Assumes no options and valid ordinary IPv4 packet. This is offline arithmetic, no crafted frames.
```mermaid
flowchart LR
 P[4000-byte IP payload] --> F1[1480 B offset 0 MF 1]
 P --> F2[1480 B offset 185 MF 1]
 P --> F3[1040 B offset 370 MF 0]
 F1 --> R[Destination reassembly]
 F2 --> R
 F3 --> R
```
### IPv4 ID interpretation
16 bits = 0–65535, not globally unique host identity. RFC 6864 limits meaning to fragmentation/reassembly; atomic datagrams need not use unique ID. Systems may use random, per-destination, per-flow or global counters, zero for atomic packets, NAT or middlebox rewriting. Source shows two IPs with consecutive 1337–1342 IDs in SIP traffic. This is a possible clue under a shared-counter hypothesis, not proof or reliable fingerprint. Distinct hosts can coincide; shared infrastructure can alter fields. Original redacted illustrative recreation:
```text
IP 192.0.2.10.5060 > 198.51.100.1.5060: SIP, length 1329, id 1337
IP 192.0.2.10.5060 > 198.51.100.1.5060: SIP, length 1329, id 1338
IP 192.0.2.10.5060 > 198.51.100.1.5060: SIP, length 1329, id 1339
IP 192.0.2.20.5060 > 198.51.100.1.5060: SIP, length 1329, id 1340
IP 192.0.2.20.5060 > 198.51.100.1.5060: SIP, length 1329, id 1341
IP 192.0.2.20.5060 > 198.51.100.1.5060: SIP, length 1329, id 1342
```
Source addresses and lab identifiers replaced with RFC 5737 documentation addresses; no live capture. SIP=Session Initiation Protocol, port 5060 convention. Source output is illustrative tcpdump-like syntax, not verified exact output. Corroborate identity using authorized asset inventory, interface records and DHCP logs, not IP ID alone.
## References
- [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293)
- [RFC 768 UDP](https://www.rfc-editor.org/rfc/rfc768)
- [RFC 791 IPv4](https://www.rfc-editor.org/rfc/rfc791)
- [RFC 6864 IPv4 ID](https://www.rfc-editor.org/rfc/rfc6864)
- [RFC 8200 IPv6](https://www.rfc-editor.org/rfc/rfc8200)
- [RFC 8900 Fragmentation Considered Fragile](https://www.rfc-editor.org/rfc/rfc8900)
- [RFC 5961 TCP robustness](https://www.rfc-editor.org/rfc/rfc5961)
- [RFC 2827 BCP 38](https://www.rfc-editor.org/rfc/rfc2827)
- [RFC 9000 QUIC](https://www.rfc-editor.org/rfc/rfc9000)
- [ping manual](https://man7.org/linux/man-pages/man8/ping.8.html)
- [traceroute manual](https://man7.org/linux/man-pages/man8/traceroute.8.html)
- [tcpdump](https://www.tcpdump.org/), [Wireshark](https://www.wireshark.org/download.html), [TShark](https://www.wireshark.org/docs/man-pages/tshark.html)
