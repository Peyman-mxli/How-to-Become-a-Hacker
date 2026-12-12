# Ncat — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What it is and why it matters
Nmap project's separate network byte-stream utility. It supports multiple transports and optional TLS; it is not the same binary as every netcat.

## How it works
A client connects to an endpoint and transfers streams; TLS can add encryption when properly configured and authenticated. It does not automatically validate application content.

## Install individually (Debian-family training guest)
Check first; run only if needed on an owned Parrot/Kali/Ubuntu environment where the package exists. No repository mixing.
```bash
apt-cache policy ncat
apt-get -s install ncat
sudo apt install ncat
ncat --version
```
policy shows installed/candidate; -s previews changes without installing; sudo elevates for the actual install; verify checks tool availability. Stop on missing candidate or unwanted removals. No command above has been executed.

## Practical exercise
Terminal A (empty disposable directory):
```bash
python3 -m http.server 8765 --bind 127.0.0.1
```
Terminal B:

```bash
printf 'GET / HTTP/1.0\r\n\r\n' | ncat -w 3 127.0.0.1 8765
```
Use empty training directory in A; B sends a single HTTP request. -w is connection timeout, not necessarily total read duration; stop with Ctrl+C if needed. Expected HTTP status and headers. Stop server after example.

## Troubleshooting and interpretation
If ncat absent check package candidate; on some platforms ships with Nmap. Use local endpoint only, no execute or relay options.

## Review
Explain the difference between transport, protocol interpretation and evidence; state which system was tested and why the observed result is limited. Record actual version, command, scope and output only after execution. Expected results are illustrative.

## References
- [Official/manual documentation](https://nmap.org/ncat/guide/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
