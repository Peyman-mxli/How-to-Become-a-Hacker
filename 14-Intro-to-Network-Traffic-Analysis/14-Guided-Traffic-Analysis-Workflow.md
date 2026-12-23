# Section 14 — Guided Lab: Traffic Analysis Workflow

[Module index](README.md) | [Expanded classroom](Section-14-Guided-Traffic-Analysis-Workflow/README.md)

## Learning objectives
Apply the earlier analysis process to an anomalous workstation connection. Define issue, authorized scope, goal, time period, known evidence and targets. Preserve the actual guided-analysis capture, perform a bounded live capture on the designated remote Wireshark interface via authorized Academy RDP, and inventory protocols, hosts and conversations. Start broad, then use targeted display filters and evidence-based reconstruction. Document timestamp, frame, stream, port, peer and source; compare with baseline and independent audit evidence. Prepare a concise summary with confidence and recommended escalation, authorized containment and recovery monitoring.

## Evidence and reasoning
The course describes an intrusive interactive connection, potential account creation and later RDP activity, followed by quarantine and incident response in the scenario. This is supplied scenario narrative, not independent confirmation. A nonstandard port is a triage clue; command-like text does not establish success, TCP 3389 does not demonstrate authenticated RDP, and source IP does not identify a human. Correlate packet chronology with authorized host logs (account creation, group membership, successful logons), process context and approved changes. Preserve original hashes; do not run recovered commands or modify hosts. Consult the included guided reference after writing your own findings.

## Progress and resources
Three private answer candidates cross-checked against two matching published walkthroughs; 120 available question XP plus 20 section XP, acceptance/earned XP unverified. The source page shows a time-limited assigned target but no connection or capture output. Actual guided PCAP, live capture and six local evidence phases pending, not an official question count. See [worksheet](Section-14-Guided-Traffic-Analysis-Workflow/Lab-Evidence.md). A separate original fixture creates harmless HTTP, status and conventional RDP-port TCP metadata plus fictional audit rows; it is not the course dataset.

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
