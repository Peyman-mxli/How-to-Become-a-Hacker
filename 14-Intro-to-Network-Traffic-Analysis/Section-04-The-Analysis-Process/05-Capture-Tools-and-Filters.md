# Capture tools, installation and filtering

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

Use existing free tools first: tcpdump and TShark for command-line packet work; Wireshark for protocol dissection; NetMiner for network forensic analysis (verify edition/platform before use). Wireshark is available natively on Windows, which is preferable for authorized Windows-interface visibility rather than assuming WSL sees physical NICs. Download official Windows installers from https://www.wireshark.org/download.html and review the Npcap installation and capture authorization choices. Offline reading does not require live capture privileges.

Ubuntu/WSL2, only if missing and installation is approved:

```bash
command -v tcpdump tshark python3
sudo apt update
sudo apt install tcpdump tshark
sudo apt install wireshark
```
Do not run graphical Wireshark as root. Follow distribution-supported capture permissions only for approved live use; an offline file requires no special live privileges. `apt update` refreshes package metadata; `apt install` installs requested packages. GUI availability in WSL depends on host setup.

### Offline inspection

```bash
tcpdump -nn -r approved.pcap 'tcp port 445 or tcp port 8080'
tshark -n -r approved.pcap -Y 'tcp.port == 445 || tcp.port == 8080'
tshark -n -r approved.pcap -q -z endpoints,ip -z conv,tcp
```
`-nn` suppresses name and service resolution in tcpdump, `-n` disables name resolution in TShark, `-r` reads a file, `-Y` applies a Wireshark display filter, `-q` suppresses routine packet output and `-z` requests statistics. TCP port filters are indicators; protocol dissection can differ from port expectations. Capture-time BPF excludes unmatched packets permanently from the capture; display filters hide packets without deleting them. Offline tcpdump BPF can select previously recorded packets without altering the input.

### Wireshark workflow

Open a permitted offline capture, select Statistics > Capture File Properties, Protocol Hierarchy, Endpoints, Conversations and I/O Graphs. Sort IPv4 endpoints by Bytes or Tx Bytes; use TCP conversations to see pairs and direction. Check whether statistics are limited to the current display filter. Endpoint totals can count the same flow at both ends.

### Optional exercise

Generate or reuse the original offline capture from Section 2 or Section 3; compare unfiltered and port-filtered views, then clear the display filter. Observe that the original file remains unchanged. Actual GUI/packet analyzer availability may vary.

References: [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html), [statistics](https://www.wireshark.org/docs/wsug_html_chunked/ChUseStatisticsMenuSection.html), [capture filters](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html), [display filters](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkDisplayFilterSection.html).
