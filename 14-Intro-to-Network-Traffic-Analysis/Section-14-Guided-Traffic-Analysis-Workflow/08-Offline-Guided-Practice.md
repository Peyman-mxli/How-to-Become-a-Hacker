# Original offline investigation exercise

[Classroom](README.md) | [Command reference](Command-Reference.md)

Generate the new local fixture: `python3 make_workflow_fixture.py workflow-demo` (Windows `py -3 make_workflow_fixture.py workflow-demo`). It creates a deterministic PCAP and fictional event CSV in a new folder; Python standard library only, no sockets or actual remote connections. Addresses are TEST-NET-1 documentation placeholders. Three separate TCP conversations: routine HTTP health request, an ordinary synthetic status exchange on a high-numbered port, and an established but empty TCP connection to the conventional RDP port. No actual shell, RDP application data, credentials, account changes or covert content. The CSV is synthetic and expressly not causal evidence.

Clear filter and count frames. Inventory TCP conversations and compare same-window baseline: approved HTTP health requests are expected, but other flows need context. Filter the fictional client and unfamiliar port, inspect status exchange, confirm the content is a harmless label, and explain why anomalous port does not prove attack. Inspect conventional RDP-port connection and distinguish TCP establishment from an authenticated RDP session. Review fictional audit rows; examine independent identifiers/approval context and do not assert the network flow created an account. Build a timeline with observed frame references, source events and confidence. Use [report template](Incident-Report-Template.md) and [worksheet](Lab-Evidence.md). 

Compare findings with expected fixture facts, then record observed tool output. For this exercise no connection to the real course environment is needed. Clean up only your own disposable output directory. The actual Academy capture and supplied guided answer key must be obtained privately and analyzed separately; never substitute this fixture for actual graded evidence.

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

## Author-side verification — December 23, 2026

Python compilation, two deterministic generations and overwrite refusal passed. Original synthetic PCAP: 29 frames, 2393 bytes, SHA-256 `f9cdc0c309bcccf77e3c8f82d90b50a167eb6d64ccca77e031661506340d75fa`. Fictional CSV: three rows, SHA-256 `3459cfea59396e02573adf12313196aa768bb06d256690ab31218d0689daa10f`. An independent Ethernet/IPv4/TCP parser verified all packet boundaries, IPv4 and TCP checksums, sequence/ACK arithmetic, three connections, expected HTTP body, benign status exchange, empty application payload and handshake of the conventional-port 3389 flow, and distinct fictional audit host/ticket contexts. Local links, eight SVG panel groups, JavaScript syntax and eight simulated-DOM assertions passed. Actual Wireshark, TShark, capinfos and browser rendering not tested. No real network activity or learner evidence supplied. The Academy PCAP must not be replaced with this fixture.
