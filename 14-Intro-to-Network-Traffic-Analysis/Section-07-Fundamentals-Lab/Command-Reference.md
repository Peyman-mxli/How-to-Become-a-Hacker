# Command reference — Fundamentals Lab

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

| Purpose | Command / components |
|---|---|
| Find tool | `command -v tcpdump` — shell command resolution |
| Version | `tcpdump --version` — build/library information |
| List interfaces | `sudo tcpdump -D` — available capture sources under approved privileges |
| Local capture | `sudo timeout -s INT 20 tcpdump -i lo -nn -c 4 'icmp and host 127.0.0.1'` — bounded count/time, localhost-only |
| Generate local traffic | `ping -c 2 127.0.0.1` — two echo requests to own loopback |
| Detailed display | `tcpdump -nnvX -r mixed.pcap` — numeric endpoints, verbose output, hex/ASCII, read path |
| Absolute sequence | `tcpdump -nnS -r mixed.pcap 'tcp'` — original numbers on TCP frames |
| Concise | `tcpdump -q -r mixed.pcap` — shorter decoded text |
| Port/direction | `tcpdump -nn -r mixed.pcap 'tcp dst port 8080'` — only destination matches |
| Negation | `tcpdump -nn -r mixed.pcap 'not udp'` — exclude UDP, retain other protocols |
| Text pipeline | `tcpdump -nn -r mixed.pcap | grep -F '192.0.2.10'` — literal search of decoded stdout |
| Binary output | `sudo tcpdump -i lo -c 4 -w local.pcap 'icmp and host 127.0.0.1'` — new owned file; stop if idle |
| Verify file | `stat -c '%s bytes' local.pcap` — GNU stat size; `sha256sum local.pcap` digest |

Options are case-sensitive. BPF filters operate on packet properties, not arbitrary summary text. Use the documented line buffering option for prompt piped output; the pipe does not depend on buffering. See the installed manual before running any unfamiliar option. Use fresh private paths and authorized interfaces only.

[Official manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [BPF syntax](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html) · [grep](https://www.gnu.org/software/grep/manual/grep.html)
