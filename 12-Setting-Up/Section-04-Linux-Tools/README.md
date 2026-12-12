# Section 04 — Linux Security Tools: Expanded Training Library

[Original Linux lesson](../04-Linux.md) · [Original tool catalog](../Tools/04-Linux-Security-Tool-Catalog.md) · [Module index](../README.md) · [Portfolio](../../README.md)

Original English-language educational expansion, December 12, 2026. All 29 entries in the learner-supplied HTB source list have separate topic directories, arranged in 13 categories. Numbering preserves the original source order within the grouped library. The original lesson and catalog remain intact.

Each chapter describes purpose, mechanism, conditional installation, local verification, practical example, interpretation, troubleshooting and reference material. Tool documentation and distribution package candidates are release-dependent. Installation commands are documented, not executed. No actual learner computer, live customer network or third-party target was accessed.

## How to study

Start with Git, Vim, Python 3 and tmux; learn TCP and HTTP with Netcat/Ncat, Nmap and curl on a loopback-only server; then review saved packet captures and web request observations. Study remaining tools by purpose. Some advanced security tools have local help/metadata or defensive conceptual exercises rather than live credential, exploitation, proxy or OSINT operations. A supported installation is not evidence of proficiency.

### Networking

- [Netcat](01-Networking/01-Netcat/README.md)
- [Ncat](01-Networking/02-Ncat/README.md)
- [Nmap](01-Networking/03-Nmap/README.md)

### Packet analysis

- [Wireshark](02-Packet-Analysis/04-Wireshark/README.md)
- [Tcpdump](02-Packet-Analysis/05-Tcpdump/README.md)

### Web security

- [FFUF](03-Web-Security/06-FFUF/README.md)
- [Gobuster](03-Web-Security/07-Gobuster/README.md)
- [ZAP](03-Web-Security/08-ZAP/README.md)
- [SQLmap](03-Web-Security/09-SQLmap/README.md)

### Authentication auditing

- [Hashcat](04-Authentication-Auditing/10-Hashcat/README.md)
- [Hydra](04-Authentication-Auditing/11-Hydra/README.md)

### Network routing

- [ProxyChains](05-Network-Routing/12-ProxyChains/README.md)

### Reverse engineering

- [Radare2](06-Reverse-Engineering/13-Radare2/README.md)

### Security assessment

- [Metasploit](07-Security-Assessment/14-Metasploit/README.md)
- [CrackMapExec](07-Security-Assessment/22-CrackMapExec/README.md)

### Programming

- [Python 2](08-Programming/15-Python-2/README.md)
- [Python 3](08-Programming/16-Python-3/README.md)

### Open-source intelligence

- [SpiderFoot](09-OSINT/17-SpiderFoot/README.md)
- [theHarvester](09-OSINT/18-theHarvester/README.md)

### Remote desktop

- [Remmina](10-Remote-Desktop/19-Remmina/README.md)
- [FreeRDP](10-Remote-Desktop/20-FreeRDP/README.md)
- [rdesktop](10-Remote-Desktop/21-rdesktop/README.md)

### File and web utilities

- [ExifTool](11-File-and-Web-Utilities/23-ExifTool/README.md)
- [cURL](11-File-and-Web-Utilities/24-cURL/README.md)

### Test data and TLS

- [SecLists](12-Test-Data-and-TLS/25-SecLists/README.md)
- [testssl.sh](12-Test-Data-and-TLS/26-testssl.sh/README.md)

### Development and terminal productivity

- [Git](13-Development/27-Git/README.md)
- [Vim](13-Development/28-Vim/README.md)
- [Tmux](13-Development/29-Tmux/README.md)

## Common installation rules

1. Check /etc/os-release and identify the correct distribution. Do not add Kali or Parrot repositories to Ubuntu/WSL.
2. Check whether the tool already exists with command -v (for data packages, inspect dpkg metadata instead).
3. Use apt-cache policy to identify package candidate and apt-get -s install to inspect dependency changes. If candidate is absent or changes are undesirable, stop and consult official supported alternatives.
4. Install only individually needed packages. Do not auto-accept removals, install all 29 at once, or replace working system dependencies.
5. Verify installed version/help and use a controlled benign example. Python 2 is obsolete and should not be installed on a normal system. CrackMapExec is historical; its maintained successor is NetExec. rdesktop is a legacy client; use supported alternatives if needed.
6. Existing WSL2 can handle many CLI examples. GUI tools and GPU/capture functionality have platform-specific prerequisites. VirtualBox is not required for this library.

## Shared loopback HTTP fixture

Use a fresh dedicated directory. Confirm the chosen port is unused; if binding fails, stop or choose another unused port and adjust all examples consistently. In terminal A:

```bash
root=$(mktemp -d) || exit 1
cd "$root" || exit 1
printf '%s\n' 'hello' > hello.txt
printf '%s\n' '<h1>Local training</h1>' > index.html
python3 -m http.server 8765 --bind 127.0.0.1
```

The temporary directory isolates served files; printf writes synthetic text; -m runs Python's HTTP-server module; --bind restricts listener to loopback. Use terminal B for the exact local examples in individual chapters. Keep both terminals in the same environment (e.g. same WSL distro). Do not use a home directory, existing repo, customer data or 0.0.0.0 binding. Ctrl+C in terminal A stops the server. After inspecting the dedicated directory, remove only the two known files and then the empty directory. No persistent service or external route is needed.

## Shared packet capture fixture

The packet-analysis examples expect an instructor-provided approved capture or a synthetic file. A no-capture-privileges alternative is to use Wireshark's text2pcap utility if installed. Create a new scratch directory and save a single synthetic byte payload in offset-based hex dump format:

```text
0000  68 65 6c 6c 6f
```

Save as training.hex. In the scratch directory run:

```bash
text2pcap -F pcap -u 12345,12346 training.hex training.pcap
tcpdump -nn -r training.pcap -c 5
```

-F pcap requests the pcap file format; -u adds synthetic UDP headers with specified ports. The result is a synthetic UDP packet, not captured traffic. In Wireshark open training.pcap and filter udp rather than tcp for this fixture. To create a TCP fixture instead, use text2pcap -F pcap -T 12345,12346 training.hex training-tcp.pcap and open it with the tcp display filter. For the original Wireshark chapter substitute the actual filename for training.pcapng. If text2pcap is missing, use an approved preexisting capture or defer. Inspect installed-version help before using the flags. No real traffic or capture privileges needed.

## Review template

Record tool/version, distribution, package source, learning objective, approved target or synthetic input, command and parameter meanings, expected output, actual output, interpretation and limitations. Never publish private logs, credentials, tokens, capture files containing personal traffic or customer evidence. Examples authored but not runtime-tested; no installation performed on learner's system.

## References

- [Parrot software management](https://parrotsec.org/docs/configuration/parrot-software-management/)
- [Kali tool index](https://www.kali.org/tools/)
- [Wireshark text2pcap reference](https://www.wireshark.org/docs/man-pages/text2pcap.html)
- [Python HTTP server](https://docs.python.org/3/library/http.server.html)
- Individual official project links appear in each chapter.
