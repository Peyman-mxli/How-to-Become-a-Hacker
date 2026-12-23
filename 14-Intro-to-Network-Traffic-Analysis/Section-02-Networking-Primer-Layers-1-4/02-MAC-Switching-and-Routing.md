# MAC addressing, switching and routing

[Class index](README.md)

MAC (Media Access Control) addresses are commonly six octets on Ethernet. Each octet is written as two hexadecimal digits; example 02:00:00:00:00:10 is locally administered unicast. The first octet's least significant bit distinguishes individual/group and its next bit distinguishes universal/local. Randomization and virtualization prevent treating it as a durable personal identifier.

In a learning switch, an arriving frame's source MAC can populate the forwarding database; an already-known destination unicast is sent toward its associated port. VLANs define logical broadcast domains. Unknown destinations may flood within the relevant VLAN subject to policy. Managed switches may also route at L3.

## Two-link example

| Field | Client-side Ethernet link | Server-side Ethernet link |
|---|---|---|
| Source MAC | 02:00:00:00:00:10 | 02:00:00:00:01:01 |
| Destination MAC | 02:00:00:00:00:01 | 02:00:00:00:01:20 |
| Source IP | 192.0.2.10 | 192.0.2.10 |
| Destination IP | 198.51.100.20 | 198.51.100.20 |
| TTL | 64 | 63 |

A router consults the most specific matching IP route, replaces link framing, decrements TTL and updates IPv4 header checksum. IP endpoints ordinarily remain unless NAT/encapsulation changes what is observed. ARP for IPv4 and IPv6 Neighbor Discovery resolve link-layer next-hop identities; off-subnet hosts do not ARP for an arbitrary remote endpoint. Ethernet identifiers do not apply to every data-link type.

## Read-only interface inventory

Ubuntu/WSL: `ip -brief link` lists abbreviated interface state and MAC, `ip -brief address` summarizes IP addresses, `ip route show` lists IPv4 routes; `ip neigh show` displays the existing neighbor cache without requiring a probe. Windows PowerShell: `Get-NetAdapter | Select-Object Name,Status,MacAddress` selects columns; `Get-NetIPConfiguration -All` includes virtual/disconnected interfaces; `Get-NetRoute -AddressFamily IPv4` limits route query. Native Windows and WSL2 guest interfaces differ. Inspect only; do not reset cache or edit routes. No local network inventory is published.

Optional: compare fictional two-link records in the generated mixed-link capture. Their common IP endpoints, matching UDP payload, differing MACs and TTL suggest one forwarding event; real captures need capture-point/time corroboration. Do not infer device identity from an isolated Ethernet address.

References: [IBM layered networking](https://developer.ibm.com/articles/iot-lp101-connectivity-network-protocols/), [RFC 826 ARP](https://www.rfc-editor.org/rfc/rfc826), [RFC 4861 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861), [Microsoft route reference](https://learn.microsoft.com/powershell/module/nettcpip/get-netroute).
