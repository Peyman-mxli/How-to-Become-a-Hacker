# Installation, capture architecture and privilege

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Prerequisites and mechanism
A shell, Linux or Unix-like OS and read access to an authorized capture are enough for offline analysis. Tcpdump uses libpcap to obtain packets and decode protocol headers. Live capture needs operating-system capture permission (often root or configured capabilities); reading a saved file does not inherently require root. A switched port normally receives only traffic forwarded to it; promiscuous mode does not change switch forwarding. Linux 'any' captures on regular interfaces with a cooked link-layer header and does not use promiscuous mode. A WSL2 instance sees its virtual network context, not automatically all Windows host traffic. Legacy WinDump is not a maintained alternative; use WSL or maintained Wireshark/TShark tools.

## Installation and validation
```bash
command -v tcpdump
which tcpdump
sudo apt update
sudo apt install tcpdump
tcpdump --version
man tcpdump
```
command -v is a shell lookup; which is a common external lookup. apt update refreshes package metadata; apt install installs the named package and dependencies. sudo authorizes an administrative action. --version reports actual build/library versions; the source 4.9.3/1.9.1/OpenSSL 1.1.1f example is historical. man opens installed documentation (q exits). Paths may be /usr/bin or /usr/sbin. If command is missing, check PATH/package state; if man is missing, use tcpdump -h or online manual.

## Optional exercise
Check only the version and manual on your own Ubuntu host, then identify one capture versus offline command. Do not install on production hosts without approval. No live traffic required.

[Ubuntu manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [Microsoft WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking)
