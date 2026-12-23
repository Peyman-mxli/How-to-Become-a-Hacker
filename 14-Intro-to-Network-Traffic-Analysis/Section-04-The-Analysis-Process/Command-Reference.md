# Analysis process command reference

[Classroom](README.md)

All file paths below are examples. Work only with approved offline files or isolated loopback exercises. Do not run these as a required lab.

| Command | Meaning and validation |
|---|---|
| `command -v tcpdump tshark python3` | Check existing executables before installation |
| `tcpdump --version` / `tshark --version` | Record tool version |
| `tcpdump -D` | List available capture interfaces; not a capture |
| `ip -br addr` / `ip -s link` | Interface summary and counters; WSL views virtual network |
| `df -h .` / `free -h` | Available disk and RAM |
| `capinfos approved.pcap` | File duration, packet count, metadata and available size information |
| `sha256sum approved.pcap` | Digest for integrity verification |
| `tcpdump -nn -r approved.pcap 'tcp port 445 or tcp port 8080'` | Offline BPF selection |
| `tshark -n -r approved.pcap -Y 'tcp.port == 445 || tcp.port == 8080'` | Offline Wireshark display expression |
| `tshark -n -r approved.pcap -q -z endpoints,ip -z conv,tcp` | Endpoint and TCP conversation statistics |
| `tshark -n -r approved.pcap -Y 'tcp.analysis.retransmission'` | TCP analysis heuristic; capture gaps can mimic retransmissions |
| `tshark -n -r approved.pcap -Y 'tcp.flags.syn == 1 && tcp.flags.ack == 0'` | Initial SYN candidates, including retransmissions |
| `python3 compare_flows.py baseline.csv observed.csv --ratio 3 --min-bytes 1000` | Original deterministic offline comparison |

### Capture option glossary

`-i` selects interface, `-s` limits snapshot bytes, `-B` configures capture buffer (tcpdump uses KiB; verify installed version), `-c` limits processed packets, `-w` writes raw capture, `-r` reads a file, `-C` rotates by file size in decimal millions of bytes, `-W` limits files with `-C` by cycling; protect original evidence. Ctrl+C stops a running foreground capture and displays statistics. Examine capture drop counts but remember they cannot measure every upstream loss. `-n` / `-nn` avoid name lookup; read-only offline analysis does not need root.

References: [Ubuntu tcpdump](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html), [capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html), [Wireshark statistics](https://www.wireshark.org/docs/wsug_html_chunked/ChUseStatisticsMenuSection.html).
