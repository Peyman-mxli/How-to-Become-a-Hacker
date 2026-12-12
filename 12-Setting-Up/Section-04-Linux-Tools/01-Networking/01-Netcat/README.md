# Netcat (nc) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What it is and why it matters
A small socket utility for transferring bytes over TCP or UDP. Unlike HTTP clients, it does not interpret the application protocol. Different nc implementations have different options.

## How it works
The client opens a socket to a listener; the operating system performs TCP connection setup, then nc copies input/output streams. EOF and connection closure vary by implementation.

## Install individually (Debian-family training guest)
Check first; run only if needed on an owned Parrot/Kali/Ubuntu environment where the package exists. No repository mixing.
```bash
apt-cache policy netcat-openbsd
apt-get -s install netcat-openbsd
sudo apt install netcat-openbsd
nc -h
```
policy shows installed/candidate; -s previews changes without installing; sudo elevates for the actual install; verify checks tool availability. Stop on missing candidate or unwanted removals. No command above has been executed.

## Practical exercise
Terminal A (empty disposable directory):
```bash
python3 -m http.server 8765 --bind 127.0.0.1
```
Terminal B:

```bash
printf 'GET / HTTP/1.0\r\n\r\n' | nc -w 3 127.0.0.1 8765
```
Run the server in an empty training directory in terminal A; run the second line in B. -w limits waiting; printf creates HTTP request with CRLF; pipe sends bytes to nc. 127.0.0.1 is the same machine. Expected HTTP response or timeout after response; Ctrl+C stops server. No shell execution, external listener or other host.

## Troubleshooting and interpretation
Connection refused means no listener or wrong port; nc -h identifies implementation. Do not use nc as a secure remote-login protocol.

## Review
Explain the difference between transport, protocol interpretation and evidence; state which system was tested and why the observed result is limited. Record actual version, command, scope and output only after execution. Expected results are illustrative.

## References
- [Official/manual documentation](https://manpages.debian.org/bookworm/netcat-openbsd/nc.1.en.html)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
