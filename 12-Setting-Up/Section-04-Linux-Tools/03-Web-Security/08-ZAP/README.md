# ZAP (Zed Attack Proxy) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What and why
A web security testing proxy with request inspection, passive analysis and optional active tests. Passive observation differs from changing or probing an application.

## Internal operation
A browser sends requests through a proxy; ZAP records requests/responses and passive rules inspect the traffic. HTTPS interception requires explicit trust configuration; no such change needed for local HTTP lab.

## Install individually
On a compatible Debian-family training environment only, check actual candidate and review simulation:
```bash
apt-cache policy zaproxy
apt-get -s install zaproxy
sudo apt install zaproxy
zaproxy --help
```
policy reads metadata; -s simulates; sudo authorizes package changes; the final command checks availability. Stop if no candidate or unexpected changes; never mix distro repositories. Installation is optional and unexecuted.

## Guided practical example
Use a new empty folder with a harmless index.html and Python HTTP server bound to 127.0.0.1:8765. Open ZAP in a separate trusted GUI environment.
```bash
zaproxy
```
Start a temporary session; use ZAP's supported Manual Explore/browser launch, browse only http://127.0.0.1:8765, inspect History and request/response panels. Do not start active scan or install CA certificates. If browser bypasses loopback, record limitation; no need to weaken browser protections. Expected GET request and 200 status. Close session and stop server.

## Troubleshooting
Package may not exist on Ubuntu; use official ZAP downloads for a supported platform, review Java requirements. GUI on WSL depends on WSLg; do not expose proxy publicly.

## Review
What input does the tool consume? What does the output prove and not prove? How would you verify the result manually on your own fixture? Record actual version and output only after execution. All results above are expected, not observed.

## References
- [Project documentation](https://www.zaproxy.org/docs/desktop/start/)
- [Kali tool index](https://www.kali.org/tools/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
