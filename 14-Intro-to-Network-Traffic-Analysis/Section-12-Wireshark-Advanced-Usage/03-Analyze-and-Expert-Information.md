# Analyze menu and expert diagnostics

[Classroom](README.md) | [Command reference](Command-Reference.md)

The Analyze menu supports protocol dissection, building/applying display filters, following streams and Expert Information. These are application features; they need not be separately installed plugins. A dissector interprets protocol fields, while filters decide which decoded packets are visible.

Select a packet field such as a destination port; right-click and prepare a filter to inspect the expression before applying it. Use a comparison rather than an ambiguous substring. Example: `tcp.port == 80 && ip.addr == 192.0.2.20`.

Expert Information groups noteworthy conditions by severity and protocol. Retransmission, duplicate ACK, out-of-order indicators and checksum errors are useful starting points, not conclusions. A capture interface may see packets out of order, drop them or record incomplete checksums due to offload. A packet marked retransmission may correspond to ordinary loss recovery. Check sequence ranges, timing and capture-drop evidence. Preserve the raw trace.

If a service runs HTTP on an unusual port and the dissector has not recognized it, Decode As can be useful on a known training capture. It changes interpretation, not original bytes. Prefer verifying the payload and port before applying overrides, reset overrides when done, and report them with the analysis. Menu names and available dissectors depend on version.

## Official references

- [Wireshark Statistics menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseStatisticsMenuSection.html)
- [Protocol hierarchy](https://www.wireshark.org/docs/wsug_html_chunked/ChStatHierarchy.html)
- [Conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Analyze menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseAnalyzeMenuSection.html)
- [Expert information](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvExpert.html)
- [Follow streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Export objects](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html)
- [FTP dissector fields](https://www.wireshark.org/docs/dfref/f/ftp.html)
- [FTP control/data channels](https://wiki.wireshark.org/FTP)
- [TCP specification, RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
- [Wireshark reassembly](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvReassemblySection.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
