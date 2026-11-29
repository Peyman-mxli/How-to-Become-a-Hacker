# TCP and UDP transport

## TCP and UDP fundamentals
Protocols standardize data formats, behavior and interoperability, often in RFCs (not all RFCs are standards). Layer 4 TCP (IP protocol 6) is a connection-oriented ordered byte stream with acknowledgments, retransmission, flow control and congestion control; UDP (IP protocol 17) is connectionless, message-oriented with no inherent ordering, retransmission, handshake or congestion control. TCP minimum header 20 bytes, UDP 8 bytes. Neither guarantees successful application processing or eventual delivery if connectivity fails. UDP is not universally faster. HTTP/1.1 and HTTP/2 typically use TCP; HTTP/3 uses QUIC over UDP, with reliability and security at QUIC layer. Streaming may use either transport, buffering and adaptive bitrate; do not infer the transport from a brand or content type.
```mermaid
sequenceDiagram
 C->>S: SYN seq 1000
 S-->>C: SYN-ACK seq 5000 ack 1001
 C->>S: ACK seq 1001 ack 5001
 Note over C,S: Established
 C->>S: 100 bytes seq 1001
 S-->>C: ACK 1101
```
SYN consumes one sequence number. ACK is next expected byte. Example 100 bytes beginning at 1001 -> next expected 1101; not an application acknowledgment. SYN synchronizes sequence, ACK validates acknowledgment field, FIN ends one sending direction (consumes sequence), RST resets, PSH requests prompt delivery, URG marks urgent pointer, ECE/CWR signal ECN. TCP streams do not preserve application message boundaries; applications frame messages. Source ports often ephemeral, destination conventional service ports. TCP graceful close often FIN/ACK in each direction; can combine ACK/FIN. UDP datagrams preserve message boundaries; one lost datagram does not trigger inherent UDP retry. UDP header fields source/destination port, length, checksum (2 bytes each); checksum generally mandatory for IPv6, optional for IPv4. TCP 20-byte header includes ports, sequence/ack, data offset, flags, window, checksum, urgent pointer; options may extend. For 100 bytes application data with IPv4 20-byte header and no options, TCP IP packet 140 bytes vs UDP 128 bytes; Ethernet framing additional. Not a speed benchmark.
```mermaid
flowchart LR
 A[Application] --> T[TCP reliable byte stream]
 A --> U[UDP datagrams]
 U --> Q[QUIC adds reliable streams and security]
 T --> I[IP]
 U --> I
```

## Local and offline examples
Windows PowerShell:
```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
ping -n 4 127.0.0.1
Test-NetConnection -ComputerName 127.0.0.1 -Port 5000
```
Last command tests local UniTrack development service only if running; TcpTestSucceeded True indicates TCP handshake, not successful HTTP authorization. -n 4 sends four echo requests on Windows. Ubuntu WSL:
```bash
ss -lntu
ping -c 4 127.0.0.1
curl -I http://127.0.0.1:5000/
```
-l listening -n numeric -t TCP -u UDP; ping -c count; curl -I sends HEAD, response depends on application. WSL loopback may not be Windows host. Illustrative output: Reply from 127.0.0.1: bytes=32 time<1ms TTL=128 (not observed). Offline capture filters tcp, udp, tcp.flags.syn == 1 && tcp.flags.ack == 0, icmp, icmp.type == 11, icmpv6, sip, rtp, dns, quic. TShark -r example.pcapng -Y "icmp" -n reads existing approved file; no file provided. Free Wireshark https://www.wireshark.org/download.html, curl https://curl.se/, iproute2, OpenSSH https://www.openssh.com/, Asterisk https://www.asterisk.org/ (VoIP software; no deployment), Linux traceroute https://man7.org/linux/man-pages/man8/traceroute.8.html. Optional Ubuntu apt install traceroute tshark only if needed; no installation. 
Python offline example:
```python
import socket
print(socket.IPPROTO_TCP, socket.IPPROTO_UDP, socket.IPPROTO_ICMP)
initial, received = 128, 122
print(initial - received)
```
Expected 6 17 1, then 6. Constants are protocol numbers, not ports. Hop count conditional on assumed initial TTL. No traffic transmitted.
## Project application
UniTrack HTTPS API over TCP 443 (or HTTP/3 if configured), local Flask TCP 5000, SMTP submission/TLS for notifications, NTP for timestamp consistency, private database network, MFA/role checks independent of port. ProTrack-MX HTTPS and Supabase RLS, realtime connections depend on implementation; no confirmed VoIP/SIP deployment. Apply service-specific firewall rules for both IP families; keep needed ICMP, do not infer exposure from conventional port. All examples fictional or local; no actual tests.

[IANA ports](https://www.iana.org/assignments/service-names-port-numbers), [IANA IP protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml), [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [UDP RFC 768](https://www.rfc-editor.org/rfc/rfc768), [QUIC RFC 9000](https://www.rfc-editor.org/rfc/rfc9000), [ICMP RFC 792](https://www.rfc-editor.org/rfc/rfc792), [ICMPv6 RFC 4443](https://www.rfc-editor.org/rfc/rfc4443), [Source Quench RFC 6633](https://www.rfc-editor.org/rfc/rfc6633), [SIP RFC 3261](https://www.rfc-editor.org/rfc/rfc3261), [RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550), [SRTP RFC 3711](https://www.rfc-editor.org/rfc/rfc3711), [IKEv2 RFC 7296](https://www.rfc-editor.org/rfc/rfc7296), [KINK RFC 4430](https://www.rfc-editor.org/rfc/rfc4430), [Linux traceroute manual](https://man7.org/linux/man-pages/man8/traceroute.8.html).