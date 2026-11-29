# TCP and UDP header and state reference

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
