# curl — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A command-line client for transferring data with URLs. It supports HTTP(S) and other protocols; not a browser or network scanner.

## How it works
curl resolves destination, connects, optionally negotiates TLS, sends a request and receives response bytes. HTTP status and curl exit status are different concepts.

## Individual installation
On an owned compatible Debian-family system, inspect candidate and simulate first.
```bash
apt-cache policy curl
apt-get -s install curl
sudo apt install curl
curl --version
```
policy reports metadata; -s previews dependency changes; sudo elevates for installation; last line checks availability. Only install when needed and available. Never mix distro repositories. No actual install performed.

## Practical example
```bash
curl --version
curl -I --max-time 5 http://127.0.0.1:8765/
```
First start python3 -m http.server 8765 --bind 127.0.0.1 in an empty scratch folder in another terminal. -I requests headers using HEAD; --max-time limits total time to five seconds; URL is loopback. Expect HTTP 200 and headers. Stop server with Ctrl+C. No credentials or remote request.

## Troubleshooting and scope
Connection refused: check local listener and port. TLS error: verify host and trusted certificates rather than using insecure flags. A 404 can still be a successful transfer unless fail behavior selected.

## Review
Identify prerequisites, inputs and expected outputs. Explain what the example does not establish. Record actual version and result only after execution. All expected outcomes are illustrative.

## References
- [Official project documentation](https://curl.se/docs/manpage.html)
- [Parrot software management](https://parrotsec.org/docs/configuration/parrot-software-management/)
