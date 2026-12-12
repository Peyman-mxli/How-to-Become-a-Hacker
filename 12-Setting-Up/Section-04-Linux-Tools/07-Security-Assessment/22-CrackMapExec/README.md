# CrackMapExec — historical; NetExec successor — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A historical network-security assessment framework for enterprise services. The maintained successor NetExec (nxc) retains its lineage; do not treat old CrackMapExec commands as current syntax.

## How it works
The framework uses protocol-specific modules to interact with network services and organize results. Authentication and administrative operations may change systems. This setup chapter intentionally limits practice to local CLI verification and protocol understanding.

## Individual installation
The commands below install the maintained successor, not the historical original. On an owned compatible Debian-family system, inspect candidate and simulate first.
```bash
apt-cache policy netexec
apt-get -s install netexec
sudo apt install netexec
nxc --version
```
policy reports metadata; -s previews dependency changes; sudo elevates for installation; last line checks availability. Only install when needed and available. Never mix distro repositories. No actual install performed.

## Practical example
```bash
nxc --version
nxc --help
```
Version identifies installed build, help shows supported protocol and global option categories. Read the output and create a fictional service inventory with columns asset, protocol, owner, authorization, authentication policy, observation. Do not execute protocol modules, supply credentials, or target any hosts. Expected local metadata only.

## Troubleshooting and scope
Original CrackMapExec is legacy; install the maintained NetExec package only if needed and offered by your distro. If unavailable consult the maintained project's official isolated installation instructions; do not run old install scripts. Executable may also be named netexec; verify actual package.

## Review
Identify prerequisites, inputs and expected outputs. Explain what the example does not establish. Record actual version and result only after execution. All expected outcomes are illustrative.

## References
- [Official project documentation](https://github.com/Pennyw0rth/NetExec)
- [Parrot software management](https://parrotsec.org/docs/configuration/parrot-software-management/)
