# Tool categories and judgment

[Classroom](../README.md)

Learn the question a tool answers, what inputs it receives, what output means, and how the result can be wrong. Tool usage and scanning are not interchangeable with validated findings.

| Tool | Primary category | Output limitation |
|---|---|---|
| Nmap | Network/service discovery | Open port is not a vulnerability; banners may be misleading |
| Wireshark | Packet/protocol analysis | Visibility depends on capture position and encryption |
| Greenbone Community Edition / OpenVAS | Vulnerability assessment | Feed coverage, version inference and false positives matter |
| Burp Suite Community | Manual web request/response analysis | Community features differ from commercial edition; manual judgment required |
| Metasploit Framework | Controlled security validation | Tool success does not establish authorization, business impact or full coverage |

Nessus is a named commercial product family; no paid edition is recommended or required here. Use no-cost training alternatives according to license and resource constraints. The official Greenbone documentation distinguishes the scanner project from its broader management stack. The framework version of Metasploit is open source; no paid product or deployment is necessary. For this section only read documentation and analyze invented outputs. Do not install, start scans or run exploitation commands. See [Nmap](https://nmap.org/book/man.html), [Wireshark](https://www.wireshark.org/docs/wsug_html_chunked/), [Greenbone](https://greenbone.github.io/docs/latest/background), [Metasploit Framework](https://docs.metasploit.com/api/), [PortSwigger free Academy](https://portswigger.net/web-security).
