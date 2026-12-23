# TShark switches, capture and output

[Classroom index](README.md)

TShark provides decoded packet summaries, details and raw bytes. Interface lists are system-specific: Ethernet/Wi-Fi, loopback, virtual bridges, tunnels and possible extcap sources (Cisco remote capture, random generator, SSH remote, UDP listener). An extcap is not necessarily a local network adapter; do not start remote or synthetic interfaces without understanding them. Numeric interface indices can change.

```bash
tshark -h
tshark -v
tshark -D
tshark -i lo -L
tshark -i lo -f 'icmp' -c 5 -a duration:15 -w local-test.pcapng
tshark -n -r local-test.pcapng -c 5
tshark -n -r local-test.pcapng -x
```
The live example is a bounded authorized loopback capture; only if permissions and interface support allow. It may contain zero matching packets unless local traffic occurs. `-D` lists interfaces, `-L` link-layer types for the selected interface, `-i` selects it, `-f` is BPF capture filter, `-c` packet-count stop condition, `-a` supports duration/filesize/packets/files criteria with semantics documented by version, `-w` raw write, `-r` read, `-x` hex/ASCII dump, `-h` help. `-P` prints summaries when writing. Use `-F pcap` when classic pcap is required, `-F pcapng` or default for pcapng; extension alone does not set format. Uppercase `-W n` stores supported network address resolution information in pcapng; it is not the filename switch. `-V` prints verbose details, `-n` disables name resolution. Use text redirection when wanting decoded text, not `-w`. The file may be overwritten by capture tools, so select a fresh private filename. Capture counts can differ from filtered views. Never treat a packet count as proof of full visibility.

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
