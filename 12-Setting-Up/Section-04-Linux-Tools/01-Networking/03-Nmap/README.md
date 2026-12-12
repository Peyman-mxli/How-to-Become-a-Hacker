# Nmap — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What it is and why it matters
Network Mapper discovers reachable services and reports port states. It is an inventory tool, not proof of vulnerability.

## How it works
A TCP connect scan asks the OS to establish a TCP connection to selected ports. Open means a listener accepted connection; closed means refused; filtered/unknown results need context.

## Install individually (Debian-family training guest)
Check first; run only if needed on an owned Parrot/Kali/Ubuntu environment where the package exists. No repository mixing.
```bash
apt-cache policy nmap
apt-get -s install nmap
sudo apt install nmap
nmap --version
```
policy shows installed/candidate; -s previews changes without installing; sudo elevates for the actual install; verify checks tool availability. Stop on missing candidate or unwanted removals. No command above has been executed.

## Practical exercise
Terminal A (empty disposable directory):
```bash
python3 -m http.server 8765 --bind 127.0.0.1
```
Terminal B:

```bash
nmap -sT -p 8765 127.0.0.1
```
A serves from empty directory, B checks a single local port. -sT = TCP connect; -p selects one port; target loopback. Expected 8765/tcp open while running, closed after server stopped if no other process uses it. Service name may be guessed from port, not identified.

## Troubleshooting and interpretation
If port not open check actual server startup and port conflict. No elevated privileges, broad ranges or remote targets needed.

## Review
Explain the difference between transport, protocol interpretation and evidence; state which system was tested and why the observed result is limited. Record actual version, command, scope and output only after execution. Expected results are illustrative.

## References
- [Official/manual documentation](https://nmap.org/book/man.html)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
