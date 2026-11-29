# Record Route and traceroute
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
