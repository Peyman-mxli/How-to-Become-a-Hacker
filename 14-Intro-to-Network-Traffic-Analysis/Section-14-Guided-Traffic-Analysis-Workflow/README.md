# Section 14 classroom — Guided Lab: Traffic Analysis Workflow

[Module index](../README.md) | [Core lesson](../14-Guided-Traffic-Analysis-Workflow.md)

Independent, English-only defensive study resources. Actual authorized guided PCAP and live evidence remain pending; the existing target listing is not verified connectivity. No assessment answers, real credentials or temporary endpoint details are published.

1. [Define the issue, mandate and investigation hypotheses](01-Issue-Scope-and-Hypotheses.md)
2. [Capture placement, RDP and evidence preservation](02-Authorized-Capture-and-Preservation.md)
3. [Inventory before filtering and compare to baseline](03-Inventory-Baseline-and-Filtering.md)
4. [Reconstruct a suspicious conversation without overclaiming](04-Conversation-Reconstruction-and-Command-Evidence.md)
5. [Assess remote desktop evidence and possible scope expansion](05-RDP-and-Potential-Lateral-Movement.md)
6. [Correlate packet observations with endpoint audit evidence](06-Host-Audit-Correlation-and-Timeline.md)
7. [Write decision-ready evidence and response recommendations](07-Reporting-Containment-and-Recovery.md)
8. [Original offline investigation exercise](08-Offline-Guided-Practice.md)

## Additional resources

- [Command reference](Command-Reference.md)
- [Evidence worksheet](Lab-Evidence.md)
- [Incident report template](Incident-Report-Template.md)
- [Original offline PCAP and synthetic audit generator](make_workflow_fixture.py)
- [Eight-panel visual atlas](Guided-Workflow-Atlas.svg)
- [Three offline learning views](Guided-Workflow-Interactive.html)
- [Separate optional worked examples](Extra-Examples/README.md)
- [Technical deep dives](Deep-Dives/README.md)
- [Original 60-mark exam](Review-and-Exam/Exam.md)
- [Explained model answers](Review-and-Exam/Answer-Key.md)

![Guided workflow atlas](Guided-Workflow-Atlas.svg)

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
