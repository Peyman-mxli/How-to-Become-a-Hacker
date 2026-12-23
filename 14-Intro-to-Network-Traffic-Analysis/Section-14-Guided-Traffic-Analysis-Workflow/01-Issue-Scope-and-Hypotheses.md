# Define the issue, mandate and investigation hypotheses

[Classroom](README.md) | [Command reference](Command-Reference.md)

An alert about an unusual connection is an observation to investigate, not a verdict. The source scenario describes a previously monitored employee workstation and a new connection not matching the baseline. The scope is explicitly the assigned Academy lab network and authorized course PCAP. Do not infer that the employee caused the activity or extend collection to unrelated systems.

Write an issue statement: "A workstation is reported to have initiated or participated in an unusual session; determine the observed peers, timing, transport, content clues and whether independent evidence supports an incident." Define time window from the first anomaly, which must be obtained from evidence; if unknown record unknown then bound collection. Identify known sources: original capture, separate live capture, network baseline, asset inventory, approved logs and the included guided reference. Determine host role, zone, expected services, authorization, data minimization and escalation owner.

Competing hypotheses include approved diagnostics, unusual legitimate application traffic, capture artifact and unauthorized interactive access. Set independent tests for each: change records, process telemetry, verified remote access logs, capture coverage, conversation patterns. A port number by itself cannot identify an application or actor. Use a narrow scope first; expand only with authorization and a documented reason.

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
