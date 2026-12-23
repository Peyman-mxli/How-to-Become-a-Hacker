# Command and filter reference — Section 02

[Class index](README.md)

| Command | Explanation |
|---|---|
| `ip -brief link` | abbreviated link/adapter state and MAC |
| `ip -brief address` | abbreviated interface IP assignments |
| `ip -6 address show` | select IPv6 address family |
| `ip route show` | query IPv4 routing table |
| `ip -6 route show` | query IPv6 routing table |
| `ip neigh show` | view local neighbor cache; no forced discovery |
| `Get-NetAdapter \| Select-Object Name,Status,MacAddress` | Windows adapter fields using pipeline and property selection |
| `Get-NetIPConfiguration -All` | include virtual/disconnected interfaces |
| `Get-NetRoute -AddressFamily IPv4` | Windows routes filtered by family |
| `Get-NetRoute -AddressFamily IPv6` | IPv6 route records |
| `python3 --version` | check existing Python |
| `python3 make-layers-fixture.py layers-demo.pcap` | generate exclusive offline file; filename positional argument |
| `sha256sum layers-demo.pcap` | digest capture bytes |
| `tcpdump -nn -r layers-demo.pcap 'tcp'` | read file, numeric endpoints, BPF filter |
| `tshark -n -r layers-demo.pcap -Y 'tcp.flags.fin == 1'` | read capture, numeric naming, FIN display filter |
| `tshark -r layers-demo.pcap -Y tcp -T fields -e frame.number -e tcp.seq_raw -e tcp.ack_raw -e tcp.len` | field output, repeatable selected columns |
| `tshark -G fields` | list field registry for installed version |

## Display filter examples

| Filter | Meaning |
|---|---|
| `eth.addr == 02:00:00:00:00:10` | Ethernet source or destination example MAC |
| `ip.addr == 192.0.2.10` | IPv4 endpoint |
| `ipv6.addr == 2001:db8::10` | IPv6 endpoint |
| `ip && udp` | IPv4 plus UDP |
| `ipv6 && udp` | IPv6 plus UDP |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Initial SYN (may include retransmission) |
| `tcp.flags.syn == 1 && tcp.flags.ack == 1` | SYN-ACK |
| `tcp.flags.fin == 1` | FIN set |
| `tcp.flags.reset == 1` | RST set |
| `tcp.port == 80` | TCP source or destination port |

BPF examples for tcpdump or capture filters: `tcp port 80`, `ip and udp`, `ip6 and udp`. Shell quotes preserve spaces. Display filters operate on decoded fields; a BPF capture filter can permanently exclude unmatched packets. All commands are read-only or generate only the synthetic output except explicit optional package installation and cleanup.

References: [Microsoft NetTCPIP](https://learn.microsoft.com/powershell/module/nettcpip/), [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html), [Wireshark filters](https://www.wireshark.org/docs/man-pages/wireshark-filter.html).
