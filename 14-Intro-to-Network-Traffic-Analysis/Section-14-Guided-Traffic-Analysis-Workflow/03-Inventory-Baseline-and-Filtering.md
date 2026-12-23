# Inventory before filtering and compare to baseline

[Classroom](README.md) | [Command reference](Command-Reference.md)

Open the unmodified capture in Wireshark. Clear any display filter. Capture File Properties or the status bar distinguishes total captured frames from displayed frames; `capinfos -c capture.pcap` independently reports file packet count. Statistics > Protocol Hierarchy, Endpoints and Conversations give overview. Compare traffic by role, direction, port, duration, byte counts, timing and frequency, not merely absolute volume. A baseline must correspond to comparable time/role; a new process or change can explain deviation.

Use a display filter such as `ip.addr == 192.0.2.10` (documentation address in the synthetic exercise). Add `&& tcp` to focus TCP. For a client-to-peer directional filter use `ip.src == 192.0.2.10 && ip.dst == 192.0.2.20`; for both directions use both ip.addr comparisons. For unusual port focus, use the observed numeric port rather than assuming a standard mapping. Do not delete noise; preserve the source. Removing ARP, DNS or UDP can hide correlation context, so record filters and revisit excluded data when necessary.

Compare protocol and port fields; even a port convention is not proof of application identity. Unexpected port, duration or bidirectional interactive-looking data is a triage clue. Look at session establishment/teardown, decoded protocol, byte directions, timing, prior occurrence and process telemetry. Expert Information detects potential anomalies, not an incident verdict. Report absolute packet total separately from filtered counts.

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
