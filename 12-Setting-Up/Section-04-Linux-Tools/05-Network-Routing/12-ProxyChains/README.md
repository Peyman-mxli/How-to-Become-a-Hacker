# ProxyChains-NG — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A wrapper that redirects supported dynamically linked application TCP connections through configured proxies. It is not a VPN, firewall, or anonymity guarantee.

## How it works
It typically uses dynamic library interposition to redirect supported socket calls. Static binaries, unsupported protocols and DNS behavior may bypass assumptions; configuration and application compatibility matter.

## Individual installation
Use a supported owned Debian-family training system. Inspect before installing:
```bash
apt-cache policy proxychains4
apt-get -s install proxychains4
sudo apt install proxychains4
command -v proxychains4
```
policy checks available/installed version; -s simulates dependency resolution; sudo elevates for actual changes; verification identifies availability. Only install if needed and available. Do not mix repositories; no installation executed.

## Practical example
```bash
command -v proxychains4
proxychains4 --help
```
command -v resolves executable from PATH; help documents config selection and usage. Inspect a fictional topology (application → approved proxy → destination) and compare it to direct routing. No proxy connection is made; no changes to system configuration. If the wrapper prints usage instead of recognizing --help, consult installed man page.

## Troubleshooting and safe use
Check binary naming and package docs; some builds provide proxychains. Avoid configuring public or unknown proxies or rerouting sensitive traffic. A proxy does not grant permission to access a destination.

## Knowledge check
Explain the tool's inputs, output limits and prerequisites. Distinguish installation success from validation of an assessment. Record the observed result only after executing the approved example; expected outputs are illustrative.

## References
- [Project or maintained distribution documentation](https://github.com/rofl0r/proxychains-ng)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)
