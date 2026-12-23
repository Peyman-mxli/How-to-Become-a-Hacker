# Section 01 command and filter reference

[Class index](README.md)

| Command / expression | Parameters and interpretation |
|---|---|
| `command -v tcpdump` | shell builtin queries executable path; no install |
| `apt-cache policy tshark` | local package metadata and candidate version |
| `sudo apt update` | privileges for refreshing package metadata |
| `sudo apt install tcpdump tshark` | installs optional distro packages; not mandatory |
| `tcpdump --version` | report version/libpcap |
| `tcpdump -D` | list capture interfaces; not a packet capture |
| `tcpdump -nn -r nta-demo.pcap 'tcp port 80'` | numeric endpoints; saved file; BPF selects either TCP endpoint port 80 |
| `tcpdump -nn -c 3 -r nta-demo.pcap` | stop after limited packets; count is packet limit |
| `tcpdump -tttt -r nta-demo.pcap` | timestamp with date; timezone matters |
| `tshark -n -r nta-demo.pcap -Y 'dns'` | numeric output; offline input; decoded DNS display filter |
| `tshark -r nta-demo.pcap -Y 'tcp.flags.syn == 1' -T fields -e frame.number -e tcp.dstport` | output selected fields; SYN includes SYN-ACK unless excluded |
| `ngrep -I nta-demo.pcap -q 'GET' 'tcp and port 80'` | offline input, quiet, regex and BPF |
| `tcpick -r nta-demo.pcap` | offline TCP connection tracking |
| `ip -brief address` | summarize Linux interfaces and address assignments |
| `ip route show` | review routing table |
| `Get-NetAdapter` | PowerShell network adapters |
| `sha256sum nta-demo.pcap` | Linux evidence digest |
| `Get-FileHash -Algorithm SHA256 .\nta-demo.pcap` | equivalent PowerShell hashing |

## Capture options (conceptual only; not required to run)

- `-i INTERFACE`: choose a capture interface within scope, not a remote arbitrary host.
- `-w FILE`: save packets to a capture file, instead of ordinary decoded text.
- `-s SNAPLEN`: captured bytes per packet (exact default/tool details vary); truncation can prevent dissection.
- `-f FILTER`: TShark capture filter, not Wireshark display syntax. tcpdump usually accepts the filter as final argument.
- `-Y FILTER`: TShark display filter; does not use libpcap expression grammar.

| BPF | Similar Wireshark display filter |
|---|---|
| `tcp` | `tcp` |
| `udp port 53` | `udp.port == 53` |
| `tcp dst port 443` | `tcp.dstport == 443` |
| `host 192.0.2.10` | `ip.addr == 192.0.2.10` for IPv4 traffic |
| `tcp and not port 443` | `tcp && !(tcp.port == 443)` |

Display and capture grammar differ, and approximate equivalents can diverge for encapsulated/fragmented traffic. Qualifiers: `src` and `dst` limit direction; `host` selects address, `net` prefix, `port` transportation endpoint, `and/or/not` Boolean logic; quote parentheses in a shell expression. Capture filtering may permanently eliminate useful packets. Start broad on authorized, bounded scope; prefer reversible display filters for investigation.

Reference: [Wireshark filters](https://wiki.wireshark.org/CaptureFilters), [TShark man page](https://www.wireshark.org/docs/man-pages/tshark.html), [tcpdump man page](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html).
