# Tcpdump command reference

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

| Operation | Syntax and parameter notes |
|---|---|
| Locate | `which tcpdump` — PATH lookup; `command -v tcpdump` shell alternative |
| Install | `sudo apt install tcpdump` — admin, package manager, package name |
| Version | `tcpdump --version` — no live capture |
| Help | `man tcpdump`, `tcpdump -h` — local manual or concise help |
| Devices | `sudo tcpdump -D` — enumerate available capture sources |
| Live | `sudo tcpdump -i lo -c 4 'icmp'` — own loopback only, count, BPF expression; Ctrl+C if stalled |
| Numeric | `tcpdump -nn -r training.pcap` — numeric host/port convention, read path |
| Link header | `tcpdump -e -r training.pcap` — display link-layer metadata |
| Hex | `tcpdump -X -r training.pcap` — hex and ASCII after link header |
| Full hex | `tcpdump -XX -r training.pcap` — include link header |
| Verbose | `tcpdump -vv -r training.pcap` — additional protocol information |
| Count | `tcpdump -c 2 -r training.pcap` — two matching packets |
| Snapshot | `sudo tcpdump -i lo -s 96 -c 4` — 96 captured bytes per frame, owned interface only |
| Absolute | `tcpdump -nnS -r training.pcap` — absolute TCP sequence numbers |
| Quiet | `tcpdump -q -r training.pcap` — less information |
| Save | `sudo tcpdump -i lo -c 4 -w owned.pcap 'icmp'` — writes binary, private new file |
| Filter | `tcpdump -nn -r training.pcap 'tcp and port 8080'` — both conditions, either port direction |

Switches with operands require them in the appropriate position. Case matters: -s and -S differ, -x and -X differ. A quoted BPF is not a Wireshark display filter. --version and man do not need root; saved-file analysis typically does not either. Use the installed man page to confirm platform behavior. No need to capture real traffic for the exercises.

[Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [BPF](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)
