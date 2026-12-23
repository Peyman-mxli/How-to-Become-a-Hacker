# Lab scope, permissions and preparation

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Objectives and authorization
Use an owned Linux VM, WSL instance or explicitly assigned training machine. Confirm that packet collection is permitted; do not capture unrelated users, production application credentials or unknown external targets. WSL2 networking may be NAT or mirrored; the guest's capture perspective is not proof of visibility across the Windows machine or physical LAN. Loopback practice validates the capture workflow but does not establish an enterprise broadcast-domain baseline. Native switch-mirror visibility requires separate authorized infrastructure access.

## Preparation and evidence
```bash
command -v tcpdump
tcpdump --version
ip -brief link
```
command is a shell builtin, -v asks command lookup to report resolution, tcpdump --version prints executable/library versions; ip -brief link lists Linux link state. If missing, install from the Ubuntu repository using approved administrative access (sudo apt update, sudo apt install tcpdump). If path is empty, distinguish missing package from missing PATH. Use a private lab folder and record the timestamp, interface, options, capture count, and actual versions. Record only non-sensitive observations publicly.

## Optional exercise
On an owned VM verify installation and document the path. Compare command lookup and installed package status; do not assume a standard path. No installation required if tool exists. [Tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [Microsoft WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking)
