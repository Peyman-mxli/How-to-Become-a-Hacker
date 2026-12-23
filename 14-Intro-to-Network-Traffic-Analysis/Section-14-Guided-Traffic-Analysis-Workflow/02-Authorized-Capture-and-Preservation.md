# Capture placement, RDP and evidence preservation

[Classroom](README.md) | [Command reference](Command-Reference.md)

For offline analysis download guided-analysis.zip from the actual Academy optional resources. Preserve it, list archive members, extract intended PCAP into a private folder, record SHA-256 and open a working copy. Do not consult the included answer key until writing initial findings, and do not upload credentials or original captures to GitHub.

The supplied page shows an assigned live target already running (time-limited); it does not establish a successful connection. Use the existing Academy VPN from your own authorized Linux/WSL2 environment or provided Pwnbox. Check `command -v xfreerdp3` (older clients may be `xfreerdp`); consult installed help. For authorized RDP only, generic syntax is `xfreerdp3 /v:<assigned-target> /u:<lab-user>` after substituting values, then enter password privately. Do not store the password or temporary target in public notes. Verify the lab host identity per authorized guidance; do not suppress certificate checks. On the remote desktop open Wireshark, identify designated ens224 from actual interface list, capture for a bounded interval and save privately. Local VPN capture sees the local observation point, not an automatic mirror of the remote network. Keep live and offline captures separate.

Evidence register: source identifier, capture location/interface, UTC acquisition times, packet count, hash, drop/snaplen metadata where available, analyst, custody transfers and storage restrictions. Preserve originals. Record whether file timestamps are capture timestamps or file-system metadata. If no packets appear, verify correct interface and capture timing before claiming no activity.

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
