# rdesktop — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A historical open-source RDP client for X11. It provides remote graphical access to an assigned Windows system. FreeRDP and Remmina may offer better compatibility with modern server security requirements.

## How it works
The client negotiates RDP capabilities, security and authentication. Older client support may not satisfy current server policy. Remote display traffic is distinct from SSH terminal traffic.

## Individual installation
On an owned compatible Debian-family system, inspect candidate and simulate first.
```bash
apt-cache policy rdesktop
apt-get -s install rdesktop
sudo apt install rdesktop
command -v rdesktop
```
policy reports metadata; -s previews dependency changes; sudo elevates for installation; last line checks availability. Only install when needed and available. Never mix distro repositories. No actual install performed.

## Practical example
```bash
rdesktop --help
```
Inspect the installed help (some releases print usage for an unsupported help option). Identify the server argument, display geometry and account options. If an owned isolated guest already supports this client, consult its manual for connecting using the exact approved address and assigned account. No remote session is required. Do not weaken NLA, TLS or firewall settings to accommodate an old client.

## Troubleshooting and scope
If unavailable or incompatible, prefer FreeRDP or Remmina. Never disable server authentication for legacy interoperability.

## Review
Identify prerequisites, inputs and expected outputs. Explain what the example does not establish. Record actual version and result only after execution. All expected outcomes are illustrative.

## References
- [Official project documentation](https://www.rdesktop.org/)
- [Parrot software management](https://parrotsec.org/docs/configuration/parrot-software-management/)
