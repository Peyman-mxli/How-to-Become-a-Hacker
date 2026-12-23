# Network conversations and top talkers

[Classroom](README.md) | [Command reference](Command-Reference.md)

An endpoint represents one address or transport socket; a conversation represents traffic between two endpoints. TCP sessions are distinguished by their source/destination IP and port pair, protocol, and connection lifetime. IPv4 conversation counters aggregate traffic across transport connections.

Fictional 10-second observation:

| Conversation | A→B bytes | B→A bytes | Total |
|---|---:|---:|---:|
| A ↔ web | 500 | 9500 | 10000 |
| B ↔ resolver | 900 | 1100 | 2000 |
| A ↔ backup | 3200 | 2800 | 6000 |

For the first row, total throughput is 10000 × 8 / 10 = 8000 bit/s (not 8000 bytes/s). Aggregate total 18000 bytes; web share is 55.56%. Do not add endpoint totals to calculate total capture bytes because each packet contributes to both endpoints. Short duration rates are not directly comparable with whole-capture rates.

Open Statistics > Conversations; inspect IPv4 and TCP separately. Sort by Bytes, compare direction counters, start time and duration, then select Apply as Filter when appropriate. Note that average rates use conversation duration. Reverse DNS names are optional labels, not identity proof. Use numeric addresses in formal evidence.

If a laptop seems slow, look for a rate change, retransmission evidence and many short flows, then correlate with DNS timing and host records. No traffic pattern alone proves a compromised device.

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
