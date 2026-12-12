# Wireshark — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What it is and why it matters
Graphical protocol analyzer that decodes capture data into frames, fields and conversations.

## How it works
Capture files store bytes and timestamps. Dissectors interpret protocol headers; display filters select what is shown, not what was collected. TLS payload generally remains encrypted.

## Install individually (Debian-family training guest)
Check first; run only if needed on an owned Parrot/Kali/Ubuntu environment where the package exists. No repository mixing.
```bash
apt-cache policy wireshark
apt-get -s install wireshark
sudo apt install wireshark
wireshark --version
```
policy shows installed/candidate; -s previews changes without installing; sudo elevates for the actual install; verify checks tool availability. Stop on missing candidate or unwanted removals. No command above has been executed.

## Practical exercise

```bash
wireshark -r training.pcapng
```
Open only a synthetic or authorized saved capture named training.pcapng, supplied by instructor or created using approved loopback example. -r reads a file; enter display filter tcp in GUI; expand Ethernet/IP/TCP layers when present. Expected matching rows, not necessarily application contents. No capture file is supplied in this chapter.

## Troubleshooting and interpretation
No GUI in headless WSL? Use tshark with -r after checking package availability. Do not grant broad capture privileges or open sensitive captures casually.

## Review
Explain the difference between transport, protocol interpretation and evidence; state which system was tested and why the observed result is limited. Record actual version, command, scope and output only after execution. Expected results are illustrative.

## References
- [Official/manual documentation](https://www.wireshark.org/docs/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
