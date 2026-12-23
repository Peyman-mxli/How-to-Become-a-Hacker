# Reconstruct a suspicious conversation without overclaiming

[Classroom](README.md) | [Command reference](Command-Reference.md)

Select an in-scope frame and use Follow > TCP Stream. Wireshark reassembles captured data by TCP sequence and separates directions; check for gaps, retransmissions and missing beginning. Record capture hash, five-tuple, stream index, relative and absolute time, source/destination roles and relevant frame references. The stream number is capture-local and can change between files.

A cleartext interactive service can expose requests, replies and command-like strings. Netcat is a networking utility, and a raw TCP connection may support benign tests or unauthorized remote access. A TCP port alone cannot distinguish them. Analyze only authorized data; do not recreate an interactive shell, run recovered commands, attempt access to peer hosts or collect unrelated secrets. Document the nature of observed requests and responses, redact secrets and never treat a command string as successful execution without corroboration.

An account-creation request, a success response, an endpoint audit event and present account state answer different questions. Treat account and privilege changes as potential evidence; do not create, elevate or delete accounts while conducting read-only packet analysis. If traffic appears encrypted, classify metadata and seek approved endpoint logs rather than claiming unseen content.

## Authoritative references

- [NIST SP 800-61 Rev. 3: Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [HTB network traffic analysis overview](https://www.hackthebox.com/blog/network-traffic-analysis)
- [Wireshark capture properties](https://www.wireshark.org/docs/wsug_html_chunked/ChStatSummary.html)
- [Wireshark conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Wireshark display filter reference](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Wireshark follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Wireshark Expert Information](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvExpert.html)
- [Microsoft event 4720: account created](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4720)
- [Microsoft event 4732: security-enabled local group membership](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732)
- [Microsoft event 4624: successful logon](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624)
- [MITRE ATT&CK T1136: Create Account](https://attack.mitre.org/techniques/T1136/)
- [MITRE ATT&CK T1021.001: Remote Desktop Protocol](https://attack.mitre.org/techniques/T1021/001/)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
