# ICMP, TTL and traceroute

## ICMP and TTL
ICMPv4 IP protocol 1; ICMPv6 next header 58. IGMP is IP protocol 2. ICMP type and code are each 8-bit values, not TCP/UDP ports. ICMP reports errors and informational messages; not all errors produce a response. Echo request/reply measures reachability and round-trip time (RTT), not application health. A firewall may drop echo. ICMPv6 additionally supports essential neighbor discovery and path MTU discovery.
| Message | IPv4 type | IPv6 type / comment |
|---|---:|---|
| Echo request | 8 | 128 |
| Echo reply | 0 | 129 |
| Destination unreachable | 3 | 1 |
| Time exceeded | 11 | 3 |
| Redirect | 5 | 137 |
| Parameter problem | 12 | 4 |
| Timestamp request/reply | 13/14 | historical IPv4 |
| Address mask request/reply | 17/18 | deprecated RFC 6918 |
| Source quench | 4 | deprecated RFC 6633; do not use |
| Packet too big | type 3 code 4 fragmentation needed | 2 |
TTL (8-bit IPv4 header field, NOT ICMP header) or IPv6 Hop Limit decrements at each forwarding router. If exhausted, packet discarded; normally ICMP Time Exceeded returned subject to policy. Original illustrative path with TTL=3, R1 forwards TTL=2, R2 forwards TTL=1, R3 discards; reply itself is separately routed. TTL not wall-clock latency. With initial TTL 10 and 5 forwarding hops, remaining 5. Received TTL 122 could indicate initial 128 and six forwarding hops; common initial Windows 128, Linux/macOS 64, some network devices/older Solaris 255; configurable, not reliable OS fingerprint. Return-path TTL measures reply path, not necessarily outgoing path.
```mermaid
flowchart LR
 S[Sender TTL 3] --> R1[R1 TTL 2]
 R1 --> R2[R2 TTL 1]
 R2 --> R3[R3 discards]
 R3 -. ICMP Time Exceeded .-> S
```
Windows tracert generally uses ICMP echo, Linux traceroute traditionally UDP probes, supports ICMP -I and TCP -T. Increasing probe TTL elicits hop responses; timeouts, asymmetric routes, load balancing and ICMP rate limits mean incomplete/multiple paths. No live tracing needed. 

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