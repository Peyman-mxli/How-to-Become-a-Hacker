# Termshark and tool selection

[Classroom index](README.md)

Termshark provides a terminal-based interface with interactive packet selection, protocol-tree and byte views, filters, conversation analysis and stream inspection where supported. It depends on installed TShark for packet analysis; not every TShark feature is available in the TUI. It can read a capture without opening a GUI, useful over an authorized remote shell on a machine already holding the file. The upstream project provides stable binaries and distro packages; prefer signed/official sources, verify availability and architecture, never blindly execute downloaded scripts.

```bash
command -v tshark
command -v termshark
apt-cache policy termshark
# If missing and explicitly approved:
sudo apt install termshark
termshark -h
termshark -r training.pcap
```
For optional practice, generate the original Section 9 capture (linked from classroom index), then open it in Termshark. Enter a display filter using the TUI filter field, choose packets, inspect protocol layers/bytes, and compare with `tshark -n -r training.pcap -Y 'dns'`. Key bindings depend on version, so use in-app help. Upstream live-capture illustration uses `termshark -i eth0 icmp`; do not assume eth0 exists, or that traffic/permissions are available. Live TUI startup can wait for traffic/initial analysis; troubleshoot file, filter, interface, privileges and terminal dimensions; do not assume waiting means capture success.

| Tool | Best fit |
|---|---|
| Wireshark | interactive desktop, complex inspection and visualization |
| TShark | headless automation, fields, reproducible filters |
| Termshark | interactive terminal investigation using TShark |
| tcpdump | lightweight BPF capture and quick packet summaries |
| Dumpcap | minimal capture engine, rotation and storage |

The same file may be opened by all supported tools; their interpretation and output formatting may differ by version and decoder.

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
