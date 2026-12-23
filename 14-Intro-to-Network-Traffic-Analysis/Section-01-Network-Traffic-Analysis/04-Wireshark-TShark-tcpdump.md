# Packet analyzers: Wireshark, TShark and tcpdump

[Class index](README.md)

## Installation and verification (optional)

Check existing tools first in Ubuntu 24.04 WSL: `command -v tcpdump`, `command -v tshark`. If absent and needed, use trusted distro repositories: `sudo apt update` refreshes package metadata; `sudo apt install tcpdump tshark` installs the two packages. sudo requests administrator privileges; these are persistent changes, so no installation is mandatory for this theory section. Choose no to optional non-root capture access unless you specifically need it; offline reading does not require elevated capture privileges. Verify `tcpdump --version` and `tshark --version`. Use `apt-cache policy tcpdump tshark` to inspect candidates. Windows: download Wireshark from the official site, verify publisher signature, install Wireshark with Npcap for permitted live capture if needed; offline reading needs no capture driver. Do not run the whole GUI as root. Review Npcap licensing before redistribution. On Ubuntu desktop Wireshark is available as `sudo apt install wireshark` if you actually need the GUI.

## Offline use

Generate the fixture as described in the offline lab. With tcpdump:

```bash
tcpdump -nn -r nta-demo.pcap 'tcp'
```

`-nn` disables host and service-name lookup; `-r` reads a file; quoted `tcp` is a libpcap expression. Output rows contain relative/clock time depending on options, source IP.port, destination IP.port, flags such as [S] and [S.] and other fields. Use `-c 3` to limit packets read/printed under the filter. `-tttt` adds date/time context; record timezone. `-D` lists available live interfaces, not traffic. Do not run live collection for this lesson.

TShark:

```bash
tshark -n -r nta-demo.pcap -Y 'tcp.flags.syn == 1 && tcp.flags.ack == 0' -T fields -e ip.src -e tcp.dstport
```

`-n` disables name resolution, `-r` selects saved capture, `-Y` selects decoded fields via display filter, `-T fields` requests tabular field output, repeating `-e` selects columns. Expected synthetic ports 80, 8080, 8443, 9000 in four rows. Output values may vary in formatting/version. `-f` is the separate libpcap capture expression option for live capture; `-i` selects an approved interface; `-w` writes capture packets rather than regular terminal summaries; `-s` limits captured bytes per packet. Avoid arbitrary snap length for evidence requiring payloads.

Wireshark: File > Open, select fixture; inspect Packet List, Packet Details and Packet Bytes; enter `tcp` in the display filter bar. Select a known HTTP packet; use Analyze > Follow > TCP Stream if available. Statistics > Conversations provides endpoint/byte summaries. Wireshark interprets protocol fields using dissectors; decoding does not equal decrypting TLS.

Troubleshooting: check relative path and permissions without sudo; inspect file format and length; verify display versus capture syntax. If checksum errors appear in real captures, offload can be a factor; this fixture builds checksums itself. Never upload sensitive PCAPs to third-party services. Delete generated fixture only after optional practice if desired.

References: [tcpdump](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html), [TShark](https://www.wireshark.org/docs/man-pages/tshark.html), [Wireshark download](https://www.wireshark.org/download.html), [Wireshark user guide](https://www.wireshark.org/docs/wsug_html_chunked/).
