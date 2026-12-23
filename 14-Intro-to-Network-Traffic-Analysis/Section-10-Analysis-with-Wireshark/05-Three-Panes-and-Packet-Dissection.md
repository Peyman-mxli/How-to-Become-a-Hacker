# The three Wireshark panes and data representation

[Classroom index](README.md)

Wireshark's main interface commonly contains a menu/toolbar, display filter field, three linked analytical panes and a status bar. Menu/toolbar actions start/stop captures, change interfaces, open/save files, find packets and access filters/statistics. Pane layout and column preferences are configurable.

Packet List: a displayed row summarizes one frame. Typical columns: No. (ordinal in original capture, not proof of actual wire arrival sequence), Time (configurable, often elapsed relative to first frame, not necessarily Unix timestamp), Source, Destination, Protocol (often highest relevant decoded protocol), Length (reported frame length, not TCP payload length), Info (dissector-specific summary). Frame numbers can skip when display filter hides other packets. Source addresses, hostname presentation and column types depend on settings.

Packet Details: expandable protocol tree starts from frame metadata and captured link layer, then network, transport, application. It reflects encapsulation, not a simple reversed OSI diagram. Choose a TCP source port or DNS field to see its interpretation and highlight corresponding bytes. Generated/reassembled values may not occupy contiguous captured bytes.

Packet Bytes: offset, hexadecimal representation and ASCII side-by-side; the default row usually shows 16 bytes. Hex represents bytes exactly; ASCII renders printable characters and placeholders for nonprintable values. Example `47 45 54 20` means G E T space. Byte offsets start at zero within a selected data source. Additional tabs can contain reassembled/decrypted data, not necessarily original single-frame bytes. Do not confuse packet length with stored length or decrypted view. Compare interpreted fields with bytes where appropriate, and use original data source when validating raw evidence. If data is truncated, encrypted, segmented or malformed, state limits.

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
