# From segments to streams

[Classroom](README.md) | [Command reference](Command-Reference.md)

TCP is a reliable ordered byte-stream transport. A packet boundary is not an application message boundary. The SYN and FIN each consume one sequence number; an ACK generally identifies the next byte expected. Each direction has independent sequence space. Follow TCP Stream reconstructs captured byte ranges and lets you separate directions.

Illustrative server payload with offsets from the first data byte:

| Arrival order | Offset | Bytes |
|---|---:|---|
| 1 | 3 | ple |
| 2 | 0 | sam |
| 3 | 0 | sam (identical retransmission) |
| 4 | 6 | newline |

The expected reconstruction is seven bytes, `sample\n`. Ordering by arrival gives the wrong string; identical overlapping bytes must not be duplicated. A gap or conflicting overlap means the analyst needs more evidence and must not silently guess.

Open a packet, choose Follow > TCP Stream, and examine the automatically selected stream filter. `tcp.stream eq 0` selects a stream index in that capture (not a portable ID or port). If a handshake is visible, confirm SYN, SYN+ACK and ACK; absence of those frames could mean observation began midstream. Stream reconstruction is possible without every handshake/teardown packet if the necessary application bytes are present. IP reassembly joins fragments of a datagram; TCP reassembly joins segments of the byte stream; application reassembly interprets messages. These are related but distinct layers.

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
