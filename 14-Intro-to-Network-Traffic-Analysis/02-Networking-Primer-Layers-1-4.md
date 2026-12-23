# Section 02 — Networking Primer: Layers 1–4

[Module index](README.md) | [Expanded classroom](Section-02-Networking-Primer-Layers-1-4/README.md) | [Previous section](01-Network-Traffic-Analysis.md)

## Objectives and prerequisites

Apply the networking models to packet captures, recognize addresses at their appropriate layers, distinguish frames and datagrams, read TCP opening and closing sequences, and understand why capture evidence may be incomplete. Review Module 07 for subnetting and routing fundamentals. All local examples use synthetic traffic and documentation addresses; no live scan or purchase is required.

## Models and PDUs

| OSI layer | Function | TCP/IP layer | Typical PDU |
|---|---|---|---|
| 7 Application | Application protocol semantics | Application | Data |
| 6 Presentation | Representation, encoding, encryption context | Application | Data |
| 5 Session | Conversation/session management | Application | Data |
| 4 Transport | End-to-end transport and endpoint multiplexing | Transport | TCP segment or UDP datagram |
| 3 Network | Logical addressing and internetwork forwarding | Internet | IP packet |
| 2 Data Link | Local-link framing and addressing | Link | Frame |
| 1 Physical | Signals and bits on medium | Link | Bits |

OSI is a seven-layer conceptual reference and protocol-independent framework; the Internet suite is typically described by four layers. Some textbooks use five layers by separating physical from link; this lesson uses the four-layer convention. Implementations do not always follow strict boundaries. A router forwards IP packets at L3; an ordinary Ethernet switch forwards frames at L2. Multilayer devices can perform both.

A PDU is the unit of information exchanged by peer entities at a layer, including relevant control information and payload. It is not always an IP packet. Encapsulation adds layer-specific control fields (and sometimes trailers). Ethernet can carry IPv4, IPv6 or other protocols such as ARP. IPv4 can carry TCP/UDP/ICMP; IPv6 can have extension headers. At a receiver, capture dissection typically starts with the outer link-layer record and then interprets IP, transport and application fields. Wireshark's Packet Details is a protocol tree, not a reversal of captured bytes. The list can include a frame metadata pseudo-layer unrelated to actual bytes; FCS may not be captured.

## Addressing mechanisms

### Link — Media Access Control

A common Ethernet address is 48 bits (six octets), shown as hexadecimal, such as 02:00:00:00:00:10. Physical/virtual Ethernet adapters usually have a MAC address; not all interfaces or data links do, and local/randomized addresses exist. Switches learn source MACs and forward known unicast toward corresponding ports. Unknown unicast/broadcast handling depends on VLAN and configuration.

Suppose a client 192.0.2.10 wants to reach 198.51.100.20 on another network. Its Ethernet destination is the local default gateway, not the server's MAC. The IP destination is still 198.51.100.20. A router consults the IP routing table and removes/replaces link-layer framing on the next Ethernet link, decrements IPv4 TTL or IPv6 Hop Limit, and forwards. NAT/tunnels may modify or encapsulate addresses. ARP resolves next-hop IPv4 link addresses; IPv6 uses Neighbor Discovery, not ARP. Do not infer a globally unique endpoint solely from a MAC.

### IP — Internet layer

IP is a connectionless, best-effort delivery protocol. It does not provide end-to-end delivery guarantees. IPv4 permits fragmentation by source or intermediate routers when allowed (DF and path MTU matter), with reassembly at destination. IPv6 fragmentation is source-only; routers do not fragment forwarded packets. Transport retransmission is different from IP fragmentation/reassembly.

| Version | Address width | Example | Header and address notes |
|---|---|---|---|
| IPv4 | 32 bits, four octets | 192.0.2.10 | Dotted decimal, each octet 0–255; variable base header length |
| IPv6 | 128 bits, sixteen octets | 2001:db8::10 | Eight 16-bit hexadecimal groups before compression; fixed 40-byte base header and possible extensions |

IPv4 allocation became more efficient through VLSM and CIDR, which allow different prefix lengths and route aggregation; these do not extend the 32-bit address space. IPv6 greatly expands it, uses multicast without broadcast, and simplifies its base header. IPsec capabilities do not make every IPv6 session automatically secure. Mobility, global addressing and privacy depend on configuration, routing and other protocols; not every interface has a public address or stable global identifier.

| IPv6 address type | Behavior |
|---|---|
| Unicast | One interface |
| Anycast | One member of a group according to routing selection |
| Multicast | Intended members of a multicast group |
| Broadcast | Not defined for IPv6 |

The course's approximately 40% adoption is a historical snapshot, not an enduring figure. Google's measurements reflect its users' IPv6 access and change daily; retrieved October 9, 2026 sample was 48.70%, not a December measurement or a census of all devices. See [Google's live statistics](https://www.google.com/intl/en/ipv6/statistics.html).

## Transport

| Characteristic | TCP | UDP |
|---|---|---|
| Establishment | Connection synchronization | No transport handshake |
| Delivery abstraction | Ordered byte stream | Independent datagrams |
| Reliability | Sequence, acknowledgments, checksum, retransmission | No built-in acknowledgment, retransmission or ordering; checksum is available (IPv4 zero exception; IPv6 generally required) |
| Flow/congestion | Receiver window and congestion control | Applications may implement their own mechanisms |
| Applications | SSH, HTTP/1.1, HTTP/2 over TCP | DNS queries, real-time media, QUIC as examples |
| Overhead | More state and handshake | Smaller base header; latency depends on application and path |

Reliable TCP delivery is not equivalent to application transaction success; receipt acknowledges bytes accepted by TCP, not whether an application processed a command. SSH is encrypted and generally runs on TCP; a packet capture does not normally expose its commands. TCP does not expose packet-sized messages to applications; the application interprets its byte stream. UDP does not inherently imply no response: a DNS query may receive a separate UDP response. DNS must also support TCP in relevant implementations. Some applications build reliability over UDP (e.g., QUIC).

## Reading a normal TCP handshake

The client initiates with SYN and its initial sequence number; server replies SYN+ACK with its independent ISN and acknowledgement; final ACK confirms the server's SYN. A SYN consumes one sequence number. ACK indicates the next byte expected; it does not itself consume sequence space. Options offered during handshake may include MSS, window scale and SACK permitted; each direction's values may differ. SYN can be retransmitted, and simultaneous-open or data-carrying handshakes are possible.

Original illustrative sequence (absolute numbers):
| Frame | Direction | Flags | SEQ | ACK |
|---|---|---|---:|---:|
| 1 | Client 51000 to server 80 | SYN | 1200 | — |
| 2 | Server 80 to client 51000 | SYN, ACK | 5000 | 1201 |
| 3 | Client 51000 to server 80 | ACK | 1201 | 5001 |

Port 51000 is an example client ephemeral port; the server's TCP port 80 conventionally carries HTTP. Ports reverse for response. Analyzer relative sequence numbers may show 0 and 1 rather than raw ISNs. A matching subsequent HTTP request supports application context, not a port-based assumption. ACKs can be cumulative, delayed, duplicate or piggybacked. Missing SYN/ACK can reflect capture start time, asymmetry or loss.

## Closing the connection

A FIN indicates the sender has no more bytes in its direction. Acknowledgment of FIN consumes one position in sequence space. Full graceful close often uses FIN+ACK, ACK, FIN+ACK, ACK; if the middle acknowledgment and endpoint's FIN are combined it can appear in three segments. Half-close is possible; RST is an abort rather than graceful close. Do not diagnose an attack merely because a FIN or last ACK is absent from the capture.

In the original offline exercise the client sends an HTTP request, receives a response, acknowledges it and initiates four-segment close. Inspect both directions and the sequence arithmetic in [TCP lifecycle](Section-02-Networking-Primer-Layers-1-4/06-TCP-Handshake-and-Teardown.md).

## Visual aids and optional practice

![Eight-panel networking primer atlas](Section-02-Networking-Primer-Layers-1-4/layers-atlas.svg)

[Offline interactive classroom](Section-02-Networking-Primer-Layers-1-4/interactive.html) demonstrates model mapping, IPv4/IPv6 formatting and TCP next-sequence arithmetic. [Optional offline lab](Section-02-Networking-Primer-Layers-1-4/08-Offline-Packet-Lab.md) includes a generated PCAP; [command reference](Section-02-Networking-Primer-Layers-1-4/Command-Reference.md).

For UniTrack and ProTrack-MX, link proxy/service telemetry, known destination ports and application status to transport evidence; review IPv4/IPv6 firewall policy consistently. Do not publish real credentials or student data; no existing vulnerability is asserted.

## Selected references

- [IBM OSI model](https://www.ibm.com/think/topics/osi-model), [RFC 1122 Internet host layers](https://www.rfc-editor.org/rfc/rfc1122), [IBM TCP/IP overview](https://www.redbooks.ibm.com/redbooks/pdfs/gg243376.pdf).
- [RFC 791 IPv4](https://www.rfc-editor.org/rfc/rfc791), [RFC 4632 CIDR](https://www.rfc-editor.org/rfc/rfc4632), [RFC 8200 IPv6](https://www.rfc-editor.org/rfc/rfc8200), [RFC 4291 IPv6 addressing](https://www.rfc-editor.org/rfc/rfc4291), [RFC 4861 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861).
- [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293), [RFC 768 UDP](https://www.rfc-editor.org/rfc/rfc768), [RFC 7766 DNS/TCP](https://www.rfc-editor.org/rfc/rfc7766), [Wireshark relative sequence numbers](https://wiki.wireshark.org/tcp_relative_sequence_numbers).
- Source: user-supplied Section 2 lesson and question list, December 22, 2026. Source graphical examples described independently; no course screenshots or restricted answers redistributed.

## Questions and Answers

Nine mandatory conceptual questions (+40 available XP each) cover layer counts, routing layer, link addressing, packet encapsulation, address length, transport semantics and handshake completion. Responses were independently cross-checked against standards and matching independent discussion; platform-specific formatting for a link-address response was also checked. Exact assessment submissions are retained privately rather than publishing a solution key. No graded practical appears. Available question XP totals 360; section shows +20; earned XP and Section 2 completion require learner evidence.
