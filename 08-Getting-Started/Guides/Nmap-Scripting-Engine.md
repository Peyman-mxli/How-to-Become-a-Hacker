# Nmap Scripting Engine

[Lesson](../07-Service-Scanning.md)

NSE Lua-based script extensions; -sC default category, --script selects scripts, -sV service probes, -A OS/version/default scripts/traceroute. Review each script documentation, behavior and scope; default does not mean entirely passive. 
| Script | Purpose |
| --- | --- |
| banner | Service identification |
| ftp-anon | Anonymous FTP availability |
| ftp-syst | FTP system information |
| http-title | Page title |
| http-server-header | HTTP Server header |
| smb-os-discovery | Reported OS |
| smb2-security-mode | SMB signing configuration |
| nbstat | NetBIOS information |
| smb2-time | Server time |
Source Citrix local locate scripts/citrix yields brute-xml, enum-apps-xml, enum-apps, enum-servers-xml, enum-servers script filenames. Local file database lookup, not scan; stale database possible. CVE-2019-19781 cited by course as Citrix vulnerability assessment context, not part of required tasks. General syntax described by course; use only approved scripts on assigned host. No brute force, vulnerability exploit, broad subnet or aggressive scan needed for mandatory questions. Script outputs: anonymous FTP allowed and code 230, pub listing; FTP STAT reports IPv4-mapped client address, user, ASCII type, bandwidth/timeout, plaintext channels, connection count; HTTP header/title PHP info; NetBIOS name, SMB signing enabled not required, time and unknown fields. Observations not confirmed vulnerabilities; historical example only. Official https://nmap.org/book/nse.html ; https://nmap.org/nsedoc/ ; https://nmap.org/book/nse-usage.html. No script executed. For projects check approved service configuration, do not expose debug info.
