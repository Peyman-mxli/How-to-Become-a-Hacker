# Display filters, comparisons and investigation

[Classroom index](README.md)

Display filters are applied while viewing a live or saved capture and hide nonmatching packets without modifying retained bytes. This language is specific to Wireshark/TShark, unlike BPF; it tests protocol presence, field presence and typed field values and can use reassembly/decoder context. Enter expressions in the main display filter bar or select a saved filter. A green field usually indicates valid syntax, red invalid, and other color warnings may appear; validity does not establish correct intent. Clear filter restores the view, not missing or discarded captured traffic.

| Display filter | Meaning |
|---|---|
| `ip.addr == 192.0.2.10` | IPv4 address on either endpoint |
| `ip.addr == 192.0.2.0/24` | IPv4 prefix membership |
| `ip.src == 192.0.2.10` / `ip.dst == 192.0.2.10` | direction |
| `dns`, `tcp`, `ftp`, `arp`, `ip` | decoded protocol presence |
| `tcp.port == 80` | either TCP port equals 80 |
| `udp.port == 53` | either UDP port equals 53 |
| `tcp.port != 80` | on recent versions, all present TCP port values differ; not all non-TCP packets |
| `not (tcp.port == 80)` | excludes TCP/80 matches, retains non-TCP too |
| `tcp and not (tcp.port == 80)` | only TCP except port 80 |
| `http.request.method == "GET"` | decoded HTTP GET |
| `dns or http` | either decoded protocol |
| `tcp.flags.syn == 1 and tcp.flags.ack == 0` | SYN without ACK |

Fields can occur multiple times (e.g., source and destination). Modern Wireshark equality matches any by default and != requires all existing instances differ; older Wireshark versions differ in this behavior. Negate the whole equality for unambiguous exclusion including packets lacking that field. To restrict protocol, explicitly include its presence. Use parentheses with and/or/not. `tcp.port == 80` matches handshakes, ACKs and other traffic independent of application; `http` selects packets with decoded HTTP and can work on alternate ports when decoded appropriately. Use Decode As only if evidence supports the protocol, and document preferences; encrypted TLS does not expose HTTP by default.

```bash
tshark -n -r training.pcap -Y 'tcp.port == 80'
tshark -n -r training.pcap -Y 'http.request' -T fields -e frame.number -e http.request.method -e http.request.uri
tshark -n -r training.pcap -Y 'dns' -T fields -e ip.src -e ip.dst -e dns.qry.name
```
Use original Section 9 fixture, verify actual tool output. First selects 11 TCP records, last 6 DNS records; HTTP decoder should show GET /health and POST /report when dissection/reassembly works. These are fixture expectations, not measured analyzer output here. For live captures, TShark display filtering can impose processing overhead; capture-filter selection is generally more efficient. Preserve original bytes to allow new questions.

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
