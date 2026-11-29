# Information security tool reference

[Lesson](../01-Infosec-Overview.md). Examples only, not required installations. Use official downloads only when a later lesson requires a tool, with authorization. Do not run scans or capture on unapproved networks.

| Tool | Purpose | Official access |
| --- | --- | --- |
| Wireshark | Inspect authorized packet captures; filter and interpret protocols | https://www.wireshark.org/download.html |
| OWASP ZAP | Web application security testing proxy | https://www.zaproxy.org/download/ |
| Burp Suite Community | Manual authorized HTTP request/response analysis | https://portswigger.net/burp/communitydownload |
| Nmap | Scoped network/service inventory | https://nmap.org/download.html |
| Lynis | Local Unix system audit | https://cisofy.com/lynis/ |
| Autopsy | Digital forensic examination | https://www.autopsy.com/download/ |
| Volatility | Memory forensic analysis | https://volatilityfoundation.org/ |
| Wazuh | Security telemetry, monitoring and alerting | https://documentation.wazuh.com/ |
| Suricata | Network security monitoring and IDS | https://suricata.io/ |

Architecture examples: proxy inspects approved client/server HTTP flow; network sensor analyzes permitted packet data; monitoring agent ships logs to a manager; forensic workstation analyzes an authorized copy rather than modifying original evidence. VPNs provide protected connectivity; firewalls enforce network policy; a SIEM centralizes and correlates security events. Backups and failover support continuity.

Windows 11/WSL2: check built-in tools before installing anything. PowerShell `Get-Command Get-FileHash` locates hash command; WSL `command -v sha256sum` prints path when installed. WSL can be opened using `wsl -d Ubuntu` (distribution name may vary; `wsl -l -v` lists distributions). For later installation consult the official platform-specific documentation, verify version/hash and follow the current lesson only. If a tool is missing, do not install automatically. Troubleshooting: confirm path, permissions, version, correct authorized lab scope and whether a tool requires a GUI or separate service. No live tests or installs today. For UniTrack/ProTrack-MX prefer local synthetic data, scoped staging checks and sanitized logs. Tool names are not evidence of security or findings.
