# Metasploit Framework — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A modular security assessment framework with exploit, auxiliary, post and payload categories. It is used for authorized vulnerability validation and defensive testing; modules differ in impact.

## How it works
The console loads module metadata and framework configuration. Modules can implement checks or state-changing actions; a module's availability does not prove a vulnerability. This setup lesson does not run modules.

## Individual installation
Use a supported owned Debian-family training system. Inspect before installing:
```bash
apt-cache policy metasploit-framework
apt-get -s install metasploit-framework
sudo apt install metasploit-framework
msfconsole --version
```
policy checks available/installed version; -s simulates dependency resolution; sudo elevates for actual changes; verification identifies availability. Only install if needed and available. Do not mix repositories; no installation executed.

## Practical example
```bash
msfconsole --version
msfconsole -q
```
-q starts console without banner. At its prompt enter help, version, then exit. These are local console operations only; no module selection, payload, database startup or target connection. Expected framework version and command help. Initialization can take time.

## Troubleshooting and safe use
Kali/Parrot may package it; on other distros use official supported installer route only if needed. Do not copy random install scripts, start public listeners or enable unnecessary services.

## Knowledge check
Explain the tool's inputs, output limits and prerequisites. Distinguish installation success from validation of an assessment. Record the observed result only after executing the approved example; expected outputs are illustrative.

## References
- [Project or maintained distribution documentation](https://docs.metasploit.com/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
