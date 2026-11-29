# Section 20 — TCP/UDP Connections

Source: learner-supplied HTB Academy Section 20, [Introduction to Networking](https://academy.hackthebox.com/course/preview/introduction-to-networking). Original expanded English explanations, standards corrections and fictional numerical examples. No mandatory questions; +10 displayed, not confirmed earned.

## TCP and UDP
Both operate at OSI Layer 4. TCP (Transmission Control Protocol, IP protocol 6, RFC 9293) provides a connection-oriented, reliable ordered byte stream, retransmission, receiver flow control and congestion control. Successful delivery is not guaranteed if the connection fails; TCP ACK does not prove application processing. UDP (User Datagram Protocol, IP protocol 17, RFC 768) provides connectionless datagrams preserving message boundaries, without built-in ordering, retransmission, flow or congestion control. UDP checksum detects accidental corruption; it is not authentication. IPv4 UDP checksum may be disabled (zero), IPv6 generally requires it with limited standardized exceptions. TCP minimum header 20 B; UDP 8 B. TCP not always slower: application and network determine performance. QUIC implements reliable streams, congestion control and authenticated encryption over UDP. DNS can use both UDP and TCP; HTTPS commonly TCP 443 or HTTP/3 over QUIC UDP 443; SSH TCP 22; SIP signaling commonly 5060 TCP/UDP (port alone not proof), RTP media often UDP. 
```mermaid
sequenceDiagram
 C->>S: SYN
 S-->>C: SYN-ACK
 C->>S: ACK
 C->>S: Data
 S-->>C: Acknowledgment
```
```mermaid
sequenceDiagram
 A->>B: UDP datagram 1
 A->>B: UDP datagram 2
 A->>B: UDP datagram 3
 Note over A,B: No UDP-level handshake or retransmission
```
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
## Record Route and traceroute
IPv4 Record Route (RR, option type 7) stores addresses of participating forwarding nodes as space permits; option includes type, length, pointer and address slots. IPv4 options max 40 B; RR normally holds at most 9 IPv4 addresses (3+9*4=39 B, padding). Routers may ignore/drop options; no guarantee every hop is recorded; return trip can differ. Linux iputils reference: ping -4 -c 1 -R 127.0.0.1 (local loopback example, not equivalent to source lab route). -4 IPv4, -c 1 one request, -R RR option. Source provided ping output with 64 ICMP bytes, ttl=63, time=11.7 ms, 1 sent/1 received, 0% loss, RTT 11.688 ms, six recorded addresses (client, intermediate, destination twice, different return intermediate, client). Interpret duplicate destination and different return addresses as possible record of both directions, not proof of complete topology. TTL 63 is remaining received TTL, cannot infer exact hops without initial TTL. 64 = 56 data + 8 ICMP header, separate IP header; source's 124 total includes 60-byte IP header with RR option. RTT is round-trip latency not one-way. Redacted route model:
```mermaid
flowchart LR
 C[Client] --> A[Outbound router]
 A --> D[Destination]
 D --> B[Return router]
 B --> C
```
Traceroute sends probes with progressively increasing IPv4 TTL or IPv6 Hop Limit. TTL expires at router -> ICMP Time Exceeded, if returned. Standard Linux traceroute commonly uses UDP probes; -I ICMP Echo, -T TCP SYN (may need privileges); Windows tracert commonly ICMP Echo. UDP method destination closed port normally ICMP Destination Unreachable/Port Unreachable; TCP method destination SYN-ACK for open port or RST for closed (middleboxes can respond/filter); ICMP method Echo Reply. No universal TCP timeout method. Timeouts show * and may reflect filtering, rate limiting or loss, not proof router down. Load balancing and asymmetric paths can vary results; hop address often router interface, not exact physical device. Use only owned/authorized destinations; no probing required today. Reference local loopback commands: Linux traceroute -n 127.0.0.1 (if installed), Windows tracert -d 127.0.0.1. -n/-d numeric no DNS lookup. Multi-hop fictional model: TTL 1 expires R1, TTL 2 expires R2, TTL 3 reaches target; actual replies depend on configuration.
```mermaid
flowchart LR
 C[Client] --> R1[Router 1] --> R2[Router 2] --> D[Destination]
```
| Probe type | Intermediate reply | Typical destination reply |
|---|---|---|
| UDP | ICMP Time Exceeded | ICMP Port Unreachable if closed |
| TCP SYN | ICMP Time Exceeded | SYN-ACK or RST |
| ICMP Echo | ICMP Time Exceeded | Echo Reply |
## TCP header and connection state
TCP segment encapsulated in IP. Base header 20 B, options up to 40 B, Data Offset 5–15 words. Source/destination ports identify transport endpoints, IPs identify network endpoints. Flow 5-tuple src IP, src port, dst IP, dst port, protocol; not proof of identity. Sequence number 32 bits identifies first byte in segment (SYN has ISN); acknowledgment number 32 bits is next expected sequence number, valid when ACK set, cumulative ACK not application confirmation. Sequence space modulo 2^32; SYN and FIN consume one, pure ACK does not. Header fields: source/destination 16 each, seq/ack 32 each, data offset 4, reserved/control bits (RFC 9293 base CWR ECE URG ACK PSH RST SYN FIN, later extensions may assign reserved bits), window 16 (advertised receive window, scaling negotiated), checksum 16 (pseudoheader + TCP header + data), urgent pointer 16 (only meaningful with URG; legacy urgent mechanism, not generic priority), options/padding. Common options MSS, window scale, SACK permitted, timestamps. PSH not message boundary; TCP byte stream needs application framing. TCP ACK does not request retransmission by itself; sender retransmits based on loss inference/timers and ACK/SACK behavior. Flow control rwnd limits receiver capacity; congestion control cwnd limits network load. 
| Flag | Meaning |
|---|---|
| SYN | Synchronize sequence numbers |
| ACK | Acknowledgment field valid |
| FIN | Sender finished sending bytes |
| RST | Reset/reject connection |
| PSH | Push function, not message boundary |
| URG | Urgent pointer valid |
| ECE/CWR | ECN congestion signaling |
Handshake toy seq C=1000 S=5000, SYN C seq1000; SYN-ACK S seq5000 ack1001; ACK C seq1001 ack5001. Client sends 100 B starting 1001, server ACK1101; next 50 B starts1101, ACK1151. If loss, receiver may ACK next missing byte; retransmitted range uses same sequence numbers. Graceful close often FIN, ACK, FIN, ACK (can combine); half-close possible; TIME_WAIT typically active closer; RST abrupt. No actual packets generated.
```mermaid
sequenceDiagram
 C->>S: SYN seq1000
 S-->>C: SYN-ACK seq5000 ack1001
 C->>S: ACK seq1001 ack5001
 C->>S: 100 bytes seq1001
 S-->>C: ACK1101
```
```mermaid
sequenceDiagram
 A->>B: FIN
 B-->>A: ACK
 B->>A: FIN
 A-->>B: ACK
```
## UDP header
Four 16-bit fields: source port (0 may indicate unused in IPv4 UDP), destination port, length (header+payload, normally min8), checksum. Normal IPv4 without options max UDP payload 65507 (65535-20-8); practical MTU often much smaller. IPv6 jumbogram exceptions outside scope. UDP datagrams independent; checksum covers pseudoheader/header/data. No inherent delivery acknowledgment; application can implement it (QUIC, DNS retries). UDP socket connect() can select peer without wire handshake. 
```text
[Source port 16][Destination port 16]
[Length 16     ][Checksum 16        ]
[Application payload                ]
```
## Blind spoofing — defensive understanding
Off-path/blind spoofing means falsifying source identity or transport information without directly observing the target flow replies. Source IP spoofing is not the same as changing destination or ordinary NAT; forged source can cause responses to route to claimed address, not actual sender. TCP acceptance requires valid connection state/sequence checks, not arbitrary source/destination ports and ISN; modern unpredictable ISNs and RFC 5961 validation improve robustness, but no absolute protection. Blind spoofing does not automatically permit interception, monitoring or establish a usable bidirectional session. Risks include disruption, false attribution and abuse of unauthenticated trust. No forged packet construction, sequence guessing, live test or evasion. Defenses: ingress/egress source validation BCP 38 (RFC 2827), topology-aware uRPF where suitable (asymmetric routing caveats), stateful firewalls, supported TCP stacks, cryptographic authentication TLS/SSH/IPsec, avoid trusting IP alone, logs/monitoring and incident investigation. TCP checksum is not cryptographic integrity. 
```mermaid
flowchart LR
 U[Untrusted traffic] --> F[Source validation and state checks]
 F --> A[Authenticated application]
 F --> L[Log rejected or anomalous traffic]
```
## Diagnostics and project applications
Windows PowerShell: Get-NetTCPConnection; Get-NetUDPEndpoint; netstat -ano; Test-NetConnection 127.0.0.1 -Port 5000 (optional owned local UniTrack if running, actually attempts local TCP connection). Linux/WSL2: ss -lnt (listening TCP numeric), ss -lnu (UDP sockets numeric), ss -tn (TCP numeric), ip route, ip -br address. Windows and WSL2 namespaces may differ. Read-only inspection commands do not establish remote connections; no command run on user's device. Sample ss output: LISTEN 0 128 127.0.0.1:5000 0.0.0.0:* (illustrative, not collected). Listener loopback only not proof externally accessible.
Offline authorized capture: tcpdump -nn -v -r example.pcap; tcpdump -nn -r example.pcap 'tcp or udp'; tshark -r example.pcapng -Y "tcp || udp" -n. -nn disables host/port name resolution, -v verbose, -r file; tcpdump capture filter syntax differs from Wireshark display filters. Filters ip, ip.id, ip.flags.mf == 1, ip.frag_offset > 0, ip.ttl, tcp, tcp.flags.syn == 1, tcp.analysis.retransmission, udp, icmp, icmpv6, sip. Analysis flags are heuristics; checksum offload can show apparent bad checksums locally; captures may be incomplete. Never publish real capture/credentials. Free tools Wireshark/TShark, tcpdump, iproute2, traceroute/iputils. No install or capture.
Offline Python packet size model:
```python
mtu = 1500
ip_header = 20
for name, transport_header in [("TCP", 20), ("UDP", 8)]:
    print(name, mtu - ip_header - transport_header)
```
Expected TCP 1460, UDP 1472. Additional offline ACK model:
```python
seq = 1001
for size in (100, 50):
    seq = (seq + size) % (2**32)
    print("Next expected sequence:", seq)
```
Expected 1101 then 1151, contiguous delivery only.
UniTrack Flask dev server 127.0.0.1:5000, HTTP typically TCP; HTTPS deployment proposal TCP 443 or HTTP/3 at supporting edge, not verified deployment. QR scan request TCP ACK does not prove DB commit; server response after transaction, idempotency and audit distinguish transport from application success. ProTrack-MX React/Supabase HTTPS and realtime WebSocket typically TCP/TLS, not necessarily UDP despite real-time use; authorization via RLS remains independent. No application changes.

## Visual companion
![TCP UDP visual atlas](Assets/20-TCP-UDP-Connections-Visual-Atlas.svg)
[Ten original framed panels](Assets/20-TCP-UDP-Connections-Visual-Atlas.svg). [Offline companion](Assets/20-TCP-UDP-Connections-Interactive.html): header size, fragmentation, traceroute and cumulative ACK models. Download HTML and open locally. Independently recreated illustrations rather than exact chat exports. No network requests.
## Technical guides
- [80 IPv4 packet structure and fragmentation](Tools/80-IPv4-Packet-Fragmentation.md)
- [81 Record Route and traceroute](Tools/81-Record-Route-Traceroute.md)
- [82 TCP and UDP headers and state](Tools/82-TCP-UDP-Headers-State.md)
- [83 Spoofing prevention and packet diagnostics](Tools/83-Spoofing-Defense-Diagnostics.md)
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

## Checkpoint
No mandatory questions or exercise. Await Mark Complete & Next and Section 21. No live tests or configuration changes.
