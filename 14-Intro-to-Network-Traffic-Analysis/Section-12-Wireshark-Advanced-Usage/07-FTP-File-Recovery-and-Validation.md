# Correlate a synthetic FTP transfer safely

[Classroom](README.md) | [Command reference](Command-Reference.md)

Work only with the course's original local fixture or explicitly authorized capture. Identify FTP control commands and the passive reply first; identify the separate data flow using its negotiated address and port, then verify direction. A display dissector may not recognize data if the negotiation was absent, truncated or encrypted.

1. Open the Section 3 fixture and use `ftp.request.command == "RETR"`; verify public.txt and the relevant control stream.
2. Inspect the passive reply and establish the server's negotiated 50000 port. Filter `tcp.port == 50000` as a correlation check; `ftp-data` depends on dissector recognition.
3. Select the actual file data connection (not port-21 control), Follow TCP Stream and choose only the server-to-client direction.
4. Choose Raw output and save the stream bytes to a new private filename. Menu labels vary with version; check the saved bytes, not the textual preview.
5. Confirm seven bytes including the newline and calculate SHA-256. Compare against the expected synthetic payload generated in chapter 8. For unknown captures, record the hash without assuming it proves completeness or original source identity.

Plain-text viewing, hex representation and raw on-disk bytes differ. Do not use combined bidirectional output for a one-direction file. Treat a capture with missing segments, truncation or conflicting overlap as potentially incomplete. Do not execute recovered objects.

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
