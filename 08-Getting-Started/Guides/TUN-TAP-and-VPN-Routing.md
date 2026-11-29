# TUN, TAP and VPN routing

[Lesson](../04-Connecting-Using-VPN.md) | [OpenVPN routing](https://openvpn.net/community-docs/setting-up-routing/) | [Prior VPN architecture](../../07-Introduction-to-Networking/Tools/08-VPN-Architecture.md). TUN passes Layer 3 IP packets; TAP passes Layer 2 Ethernet frames, supporting bridging. VPN encapsulation outer IP/transport/framing and protected inner packet; ISP carries encrypted outer traffic. Split selects specific routes, full includes default Internet traffic if allowed; endpoint underlying route still required, DNS/IPv6 policy matters. Read-only commands:
```bash
ifconfig
ip -br addr
ip addr show dev tun0
ip link show dev tun0
netstat -rn
ip route
ip route get 10.129.25.40
```
Legacy net-tools optional; no installation necessary. -br brief, dev interface, -r routes, -n numeric. Route get calculates route without sending packet. Historical source, not assigned target.
| Interface field | Meaning |
| --- | --- |
| tun0 | Virtual tunnel interface |
| flags=4305 | Numeric flags |
| UP | Administratively enabled |
| POINTOPOINT | Point-to-point semantics |
| RUNNING | Operational flag under driver semantics |
| NOARP | Traditional ARP not used |
| MULTICAST | Multicast capability |
| mtu 1500 | Maximum transmission unit in bytes |
| inet | IPv4 address |
| netmask | IPv4 subnet mask |
| destination | Reported point-to-point peer/destination field |
| inet6 | IPv6 address |
| prefixlen 64 | 64-bit IPv6 prefix |
| scopeid 0x0 <global> | Global scope, not proof of public reachability |
| fe80:: | Link-local prefix |
| scopeid 0x20 <link> | Link-local scope |
| unspec | Unspecified link-layer address representation |
| txqueuelen | Transmit queue length |
/23 = 9 host bits, 512 total, conventional 510 usable; 10.10.14.0–10.10.15.255, mask 255.255.254.0, first .14.1 last .15.254. Point-to-point allocation differs. /16 10.129.0.0 has 65,536 total IPv4 addresses (not permission to access them). Historical routes:
| Prefix | Next hop | Interface |
| --- | --- | --- |
| 10.10.14.0/23 | Directly connected | tun0 |
| 10.129.0.0/16 | 10.10.14.1 | tun0 |
| 192.168.1.0/24 | Directly connected | eth0 |
| 0.0.0.0/0 | 192.168.1.2 | eth0 |
Longest prefix: compare floor(unsigned IPv4 integer / 2^(32-prefix)); choose largest matching prefix in applicable table. Example 10.129.25.40 via tun0 and 10.10.14.1; 10.10.15.12 direct tun0; 192.168.1.50 direct eth0; 203.0.113.10 default eth0. Policy rules/metrics/IPv6 complicate. netstat columns Destination, Gateway, Genmask, Flags (U/G), MSS, Window, irtt, Iface as lesson. [Offline explorer](../Assets/04-VPN-Interactive.html). If route unexpected, verify actual profile, route table and competing networks without changing routes blindly. No packet transmitted. For approved private project staging validate expected routes, not public exposure.