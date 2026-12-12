# FreeRDP (xfreerdp) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
Open-source RDP protocol implementation and client. xfreerdp is the X11 client; newer packages can use xfreerdp3.

## Internal operation
It establishes RDP transport, negotiates security and authenticates an authorized identity. The remote desktop remains on server; the client displays its session.

## Individual installation or legacy policy
Check the actual available package(s), simulate before changes, and install only if needed on supported Debian-family training system:
```bash
apt-cache policy freerdp2-x11 freerdp3-x11
apt-get -s install freerdp2-x11
sudo apt install freerdp2-x11
command -v xfreerdp; command -v xfreerdp3
```
If candidate is absent, stop; use official supported alternative. policy reads metadata, -s simulates, sudo authorizes package changes. No installation executed.

## Practical example
```bash
command -v xfreerdp
command -v xfreerdp3
```
Find actual installed binary and read its /help or /version as supported. In an already configured isolated owned guest, use the verified executable with /v:PRIVATE_VM_ADDRESS and /u:ASSIGNED_USER, replacing both placeholders; omit password arguments and verify server certificate through approved procedure. If no such guest, use help only. No actual session observed.

## Troubleshooting
Check freerdp3-x11 and freerdp2-x11 candidates; choose one supported available package, not both blindly. Headless WSL may lack GUI. Do not use certificate-ignore flags.

## Review
Explain why the tool is used, what inputs are needed, and what evidence the example can establish. Document actual versions and results only after execution. Examples are illustrative, not observed.

## References
- [Official project documentation](https://github.com/FreeRDP/FreeRDP)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
