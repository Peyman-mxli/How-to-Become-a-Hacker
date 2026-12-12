# Tcpdump — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What it is and why it matters
Command-line packet analyzer based on libpcap; reads saved captures or observes permitted interfaces.

## How it works
Capture filters select packets at collection, while output formats summarize addresses, ports and flags. Packet capture can reveal sensitive data.

## Install individually (Debian-family training guest)
Check first; run only if needed on an owned Parrot/Kali/Ubuntu environment where the package exists. No repository mixing.
```bash
apt-cache policy tcpdump
apt-get -s install tcpdump
sudo apt install tcpdump
tcpdump --version
```
policy shows installed/candidate; -s previews changes without installing; sudo elevates for the actual install; verify checks tool availability. Stop on missing candidate or unwanted removals. No command above has been executed.

## Practical exercise

```bash
tcpdump -nn -r training.pcap -c 5
```
Use an instructor-provided synthetic capture. -nn disables name and port resolution; -r reads file; -c limits to five matching packets. Expect timestamp and endpoint/protocol summaries. No network capture or root permission needed for readable file.

## Troubleshooting and interpretation
Missing file: obtain approved fixture first. Format support varies with libpcap. Do not capture third-party traffic or elevate solely to read a file.

## Review
Explain the difference between transport, protocol interpretation and evidence; state which system was tested and why the observed result is limited. Record actual version, command, scope and output only after execution. Expected results are illustrative.

## References
- [Official/manual documentation](https://www.tcpdump.org/manpages/tcpdump.1.html)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
