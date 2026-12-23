# IPv6 addresses and packet interpretation

[Class index](README.md)

The base IPv6 header has version, traffic class, flow label, payload length, next header, hop limit, source and destination. Address width is 128 bits; notation uses eight 16-bit hexadecimal groups. Suppress leading zeroes within a group; use double colon at most once to compress contiguous all-zero groups.

Example:
- Full: 2001:0db8:0000:0000:0000:0000:0000:0010
- Compressed: 2001:db8::10
- Prefix: 2001:db8::/64 (documentation addresses only).

| Type | Illustration |
|---|---|
| Unicast | One interface, e.g., documentation 2001:db8::10 |
| Link-local unicast | fe80::/10 scope, cannot ordinarily route beyond local link |
| Anycast | Same address assigned to multiple interfaces, routing chooses a reachable member |
| Multicast | ff00::/8 group selection, scope and membership matter |
| Broadcast | No IPv6 broadcast address |

IPv6 has a fixed 40-byte base header with extension headers; forwarding routers do not fragment packets (source uses Fragment extension when needed). The Next Header chain matters when determining TCP/UDP/ICMPv6. There is no IPv6 base header checksum. Neighbor Discovery replaces IPv4-style ARP, relying on ICMPv6. IPsec can protect IPv6 as configured, not all traffic automatically; globally routable addresses require suitable configuration and firewalls. IP mobility requires additional mechanisms. Avoid overgeneralizing deployment rates: Google's variable metric covers accesses to Google, not all devices. October 9, 2026 displayed 48.70% in one retrieved snapshot.

Optional: `python3 -c "import ipaddress; a=ipaddress.IPv6Address('2001:db8::10'); print(a.exploded); print(a.compressed)"` prints equivalent forms. In Wireshark open fixture and select `ipv6 && udp`. Expect two synthetic IPv6 UDP DNS records; inspect source/destination and hop limit. Note decimal/hex notation and distinguish IPv6 multicast from Ethernet multicast.

References: [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200), [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291), [RFC 5952 text representation](https://www.rfc-editor.org/rfc/rfc5952), [Google IPv6 statistics](https://www.google.com/intl/en/ipv6/statistics.html).
