# Spoofing defense and packet diagnostics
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
