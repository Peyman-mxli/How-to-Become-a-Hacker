# Statistics: visibility before interpretation

[Classroom](README.md) | [Command reference](Command-Reference.md)

Use the menu to inventory a saved capture before choosing a detailed filter. A protocol hierarchy is a nested dissection tree (Ethernet → IP → TCP → HTTP), not a flat inventory of mutually exclusive packets. Parent totals include descendants, so adding percentages across layers double-counts. A high packet count is not automatically high byte volume or malicious behavior.

| View | Question | Important limitation |
|---|---|---|
| Capture File Properties | How long, how many packets, which capture format? | Captured length is not always wire length. |
| Protocol Hierarchy | Which protocols are recognized? | Unknown or encrypted application traffic can remain TCP/TLS. |
| Endpoints | Which individual addresses or transport endpoints appear? | A NAT address can represent multiple devices. |
| Conversations | Which pairs exchange traffic? | One IP pair may contain multiple TCP sessions. |
| I/O Graphs | When do packet/byte rates change? | Bursts need a baseline and observation context. |

Open the synthetic Section 3 capture (see chapter 8). Record unfiltered counts, then apply HTTP display filtering and compare the views. Dialogs may offer a limit-to-display-filter option; record whether it is enabled. Do not mistake a display selection for deletion or permanent packet filtering.

Expected fixture facts: 67 frames total, one HTTP flow, one FTP control flow and one separate FTP data flow. Exact protocol hierarchy labels can vary with dissector versions. A real capture may contain retransmissions and unrelated traffic. Document capture interval, filter, Wireshark version, and the denominator of any percentage. Compare top senders by both packets and bytes before interpreting them.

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
