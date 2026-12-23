# Content visibility, evidence integrity and safe handling

[Deep dives](../README.md) | [Classroom](../../README.md)

Unencrypted HTTP exposes messages when dissection succeeds; TLS protects payloads and may also conceal handshake information depending on version. Wireshark may decrypt compatible sessions with authorized secret material; neither observing TCP 443 nor knowing a server certificate provides plaintext automatically. Avoid attempting to recover private data or publishing captured login material. Object export can expose dangerous file types, and a displayed MIME type or extension is untrusted. Save to a restricted directory using your own name, record SHA-256 and byte length, never execute suspect objects. A matching hash proves bytes match the reference, not source identity, legal authorization or execution. Preserve input and report unknowns.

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
