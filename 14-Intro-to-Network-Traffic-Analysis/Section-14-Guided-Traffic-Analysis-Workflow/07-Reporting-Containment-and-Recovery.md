# Write decision-ready evidence and response recommendations

[Classroom](README.md) | [Command reference](Command-Reference.md)

Use a structured report: executive summary, scope/time, evidence sources and hashes, observations with identifiers, hypotheses/confidence, limitations, potential impact, recommended next actions and owner. A statement like "TCP connection observed between A and B" is a fact when supported by matching frames; "possible remote access outside baseline" is an inference; "account successfully created" requires appropriate independent corroboration.

If evidence meets an organization's escalation threshold, notify the authorized incident lead, preserve volatile and persistent evidence via the designated team, and recommend proportional containment based on business impact. Isolation of a workstation may interrupt critical services; confirm authority and evidence preservation before action. Limit scope, preserve logs, validate accounts and access paths, and investigate affected peers. Recovery requires remediation verification, monitored return to service and lessons learned. Do not automatically quarantine, disable accounts, kill processes or change firewall policy during this training analysis.

NIST SP 800-61 Rev. 3 integrates incident response with CSF 2.0 risk management and emphasizes detection, response and recovery. Separate potential indicators from confirmed impact. Record what was not captured or verified; absence of traffic after containment does not always establish remediation. The scenario's supplied conclusion reports quarantine and a further IR investigation, not actions executed by this assistant or learner.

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
