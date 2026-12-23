# Assess remote desktop evidence and possible scope expansion

[Classroom](README.md) | [Command reference](Command-Reference.md)

RDP commonly uses TCP/UDP 3389, but alternate ports and gateways exist. `tcp.port == 3389 || udp.port == 3389` is a conventional-port triage expression, not an application proof. Confirm decoded protocol when possible. A SYN is a connection attempt; a successful three-way handshake establishes a TCP connection; a securely authenticated RDP logon requires additional protocol/host evidence. A successful logon does not alone establish malicious intent.

Possible lateral movement is an inference that an adversary has moved between systems using a remote service. MITRE ATT&CK T1021.001 describes adversarial RDP use, and T1136 account creation describes possible persistence. Both are useful hypothesis labels only when evidence fits. Ordinary authorized support sessions can have identical transport metadata. Collect approved change tickets, asset roles, target security logs and source process details before attributing activity.

The course scenario reports subsequent RDP activity and containment by its fictional incident-response team. This is supplied narrative, not a verified learner observation. Preserve separate captures and their time ranges. Encrypted RDP payloads usually require appropriate authorized secrets/conditions to decrypt; this section does not supply or attempt decryption. Do not identify an account from port traffic alone.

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
