# Remmina — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A graphical client for authorized remote desktop sessions, including RDP and other protocols through plugins. Client and server roles are distinct.

## Internal operation
The client negotiates connection and authentication with an assigned server; certificate verification and approved credentials protect the session. RDP carries display/input rather than copying an OS.

## Individual installation or legacy policy
Check the actual available package(s), simulate before changes, and install only if needed on supported Debian-family training system:
```bash
apt-cache policy remmina remmina-plugin-rdp
apt-get -s install remmina remmina-plugin-rdp
sudo apt install remmina remmina-plugin-rdp
remmina --version
```
If candidate is absent, stop; use official supported alternative. policy reads metadata, -s simulates, sudo authorizes package changes. No installation executed.

## Practical example
```bash
remmina
```
Open the GUI and inspect a new RDP profile without saving real credentials. If you already own an approved isolated Windows guest with RDP configured, enter its exact private address, verify certificate/identity, use assigned account and disconnect normally. Otherwise stop at profile screen. Never enable RDP or open firewall rules just for setup.

## Troubleshooting
WSL GUI needs WSLg or supported GUI environment. If plugin missing check distro package. Connection refusal can indicate service, route or policy; do not weaken certificate checking.

## Review
Explain why the tool is used, what inputs are needed, and what evidence the example can establish. Document actual versions and results only after execution. Examples are illustrative, not observed.

## References
- [Official project documentation](https://remmina.org/how-to-install-remmina/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
