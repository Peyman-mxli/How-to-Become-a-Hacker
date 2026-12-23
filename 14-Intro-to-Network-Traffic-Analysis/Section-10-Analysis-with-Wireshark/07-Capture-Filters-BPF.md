# Capture filters: BPF syntax

[Classroom index](README.md)

Capture filters are set before capture and select which packets enter the retained capture. Rejected packets are unavailable later from that file. Wireshark uses libpcap/Npcap filter syntax; TShark `-f` and GUI Capture > Options use BPF, not Wireshark display filter fields. The GUI Manage Capture Filters dialog is a list of reusable expressions. A filter can be syntactically valid but still answer the wrong question.

| BPF example | Meaning |
|---|---|
| `host 192.0.2.10` | either address endpoint |
| `net 192.0.2.0/24` | either endpoint in prefix |
| `src net 192.0.2.0/24` / `dst net 192.0.2.0/24` | explicit direction |
| `port 80` | either transport endpoint port, where applicable |
| `not port 80` | exclude matches; includes traffic without that port |
| `port 80 and port 12345` | both conditions on the same packet (can match opposing ports) |
| `port 80 or port 443` | match either alternative |
| `portrange 8000-9000` | inclusive range |
| `ip`, `ip6`, `tcp`, `udp` | protocol primitives |
| `ether host 02:00:00:00:00:01` | MAC endpoint, not an IP |
| `ether broadcast` | Ethernet broadcast destination |
| `ether multicast` | Ethernet group destination (includes broadcast) |
| `not ether multicast` | unicast destination on Ethernet |

Bare `ether` is a qualifier, not a general valid standalone protocol test; explicit link-layer contexts matter. `src` and `dst` are valid direction syntax. Generic broadcast/multicast behavior can depend on protocol/link type; IPv4 broadcast match may require netmask. A simple port match cannot prove application protocol. Use explicit parentheses and quote shell expressions:
```bash
tshark -i lo -f 'tcp and (port 8000 or port 8080)' -a duration:10 -w bounded.pcapng
```
Illustrative authorized loopback capture only; ensure permissions and new file, and stop even if no matching traffic. If preserving evidence broadly is appropriate, save full authorized data and use reversible display filters afterward. Never capture unauthorized traffic.

## References

- [Wireshark user's guide](https://www.wireshark.org/docs/wsug_html_chunked/)
- [System requirements](https://www.wireshark.org/docs/wsug_html_chunked/ChIntroPlatforms.html)
- [Windows installation](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallWinInstall.html)
- [Wireshark download](https://www.wireshark.org/download.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Dumpcap manual](https://www.wireshark.org/docs/man-pages/dumpcap.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Termshark upstream](https://github.com/gcla/termshark)
