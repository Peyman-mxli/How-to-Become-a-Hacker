# Command reference — authorized offline analysis

[Classroom](README.md)

Replace capture.pcap with your actual local filename. All commands are read-only unless writing an explicitly named new output. Root is normally unnecessary for readable files. Numeric rendering improves repeatability.

| Command or flag | Meaning |
|---|---|
| `command -v tcpdump` | Locate executable |
| `ls -lh -- capture.pcap` | Confirm file and size |
| `file -- capture.pcap` | Identify file format |
| `sha256sum -- capture.pcap` | Record content digest |
| `tcpdump -nn -r capture.pcap -c 20` | Unfiltered initial 20 packets |
| `tcpdump -nn -r capture.pcap 'tcp or udp'` | Transport candidates |
| `tcpdump -nn -S -r capture.pcap 'tcp'` | Raw absolute sequence numbers |
| `TZ=UTC tcpdump -nn -tttt -r capture.pcap` | UTC full timestamp |
| `tcpdump -nn -vv -r capture.pcap 'port 53'` | DNS candidate traffic and detailed decoding |
| `tcpdump -nn -X -r capture.pcap 'tcp port 80'` | Hex and ASCII for web candidates |
| `tshark -n -r capture.pcap -Y dns` | Dissector-aware display selection |
| `tshark -n -r capture.pcap -q -z conv,tcp` | TCP endpoint conversation table |
| `tcp.flags.syn == 1` | Wireshark/TShark display filter, not BPF |
| `tcp.stream == 0` | Follow a selected stream index, replace with observed index |
| `dns.flags.response == 1` | DNS responses rather than queries |
| `http.request` / `http.response` | Decoded HTTP messages |
| `-T fields -e FIELD` | TShark field extraction |
| `sort \| uniq -c \| sort -nr` | Sort, count equal lines and rank numerically; validate occurrences |

Inspect complete TCP conversation before deciding establishment. When using a file where packet timestamps are unexpectedly reordered, note frame order and capture time separately. `-f` in TShark is capture filter syntax, `-Y` display filter syntax. Review actual installed version and fields (e.g. `tshark -G fields`).

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
