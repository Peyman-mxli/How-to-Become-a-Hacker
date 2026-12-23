# Command reference

[Classroom](README.md)

| Command / switch | Purpose |
|---|---|
| `command -v wireshark` / `which tshark` | Locate tools via PATH |
| `apt-cache policy wireshark tshark termshark` | Inspect package candidates |
| `tshark -h` / `tshark -v` | Help / version |
| `tshark -D` | Show interfaces |
| `tshark -i lo -L` | List link types for chosen interface |
| `-i interface` | Choose interface or observed index |
| `-f 'host ADDRESS'` | Live BPF capture filter |
| `-Y 'ip.addr == ADDRESS'` | Wireshark display filter |
| `-c count` / `-a duration:10` | Stop on packet count / elapsed time |
| `-r capture.pcap` | Read existing raw capture |
| `-w output.pcapng` | Write raw packets |
| `-F pcap` / `-F pcapng` | Explicit output file format |
| `-W n` | Store name resolution information where supported (pcapng) |
| `-P` / `-V` | Print summaries while writing / detailed dissection |
| `-x` / `-n` | Hex + ASCII dump / no name resolution |
| `-T fields -e FIELD` | Select named fields to print |
| `termshark -r training.pcap` | Open original fixture in TUI |
| `capinfos training.pcap` | Inspect format and metadata |
| `sha256sum training.pcap` | Record content digest |

```bash
tshark -n -r training.pcap -Y 'dns' -T fields -e frame.number -e dns.qry.name
tshark -n -r training.pcap -Y 'http.request.method == "GET"' -x
tshark -n -r training.pcap -F pcapng -w converted.pcapng
```
Commands refer to an original local educational fixture; use a fresh private output name; confirm analyzer version/availability. No root necessary to read authorized files. Do not confuse decoded output or file extension with raw file format.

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
