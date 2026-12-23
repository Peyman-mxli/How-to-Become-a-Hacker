# Section 10 — Analysis with Wireshark

[Module index](README.md) | [Expanded classroom](Section-10-Analysis-with-Wireshark/README.md) | [Section 09](09-Interrogating-Network-Traffic.md)

## Objectives

Understand Wireshark and TShark architecture, free platform requirements and authorization, Termshark, essential TShark switches, the three linked panes, capture lifecycle, file formats and differences between capture and display filtering.

| Topic | Outcome |
|---|---|
| Platform | Choose desktop, command line or terminal UI appropriately |
| Capture | Identify interfaces, link types, bounded capture and privileged driver role |
| Decode | Interpret packet list, details and byte representation |
| Storage | Choose PCAP or PCAPNG explicitly; preserve originals |
| Filtering | Distinguish BPF before capture from dissector-based display selection |
| Analysis | Distinguish port match from a decoded application and verify fields |

Important clarifications: modern Windows support is 64-bit; old architecture requirements are historical; lowercase -w writes capture files, uppercase -W controls extra supported metadata, -F sets output format, -x prints hex/ASCII. Time display is configurable, capture filters discard nonmatches in live capture, display filters hide rather than delete, field comparisons differ from BPF, and non-TCP packets need explicit intent when excluding TCP port values. No keys or real sensitive packet data are required.

Six conceptual questions (+240 available question XP and +20 section XP); independently corroborated exact responses supplied privately. Acceptance/earned XP not verified. No separate mandatory hands-on task specified in this lesson; previous Sections 7 and 9 practical milestones remain pending. Optional original practice in classroom only.

## References

- [Wireshark user's guide](https://www.wireshark.org/docs/wsug_html_chunked/)
- [System requirements](https://www.wireshark.org/docs/wsug_html_chunked/ChIntroPlatforms.html)
- [Windows installation](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallWinInstall.html)
- [Wireshark download](https://www.wireshark.org/download.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Dumpcap manual](https://www.wireshark.org/docs/man-pages/dumpcap.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Termshark upstream](https://github.com/gcla/termshark)
