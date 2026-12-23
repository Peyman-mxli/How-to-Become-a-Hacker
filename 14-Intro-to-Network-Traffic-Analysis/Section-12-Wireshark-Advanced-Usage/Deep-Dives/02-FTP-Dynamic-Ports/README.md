# Active and passive data connection correlation

[Deep dives](../README.md) | [Classroom](../../README.md)

The control channel is separate from data. Active mode commonly has the server initiate data toward a client-selected listener (server port 20 convention); passive mode uses a dynamically negotiated server-side listener. For classic IPv4 227 responses, high/low bytes p1,p2 represent 256*p1+p2, both 0–255. Extended passive mode can report the port directly and avoids encoding an IPv4 address. Some NAT devices or encrypted control paths complicate interpretation. Fixed port filters do not identify every transfer; correlate the negotiated endpoint, timing, control command and transfer direction. A firewall's rule set is not identical to observed packet evidence. Do not confuse FTPS with SFTP.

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
