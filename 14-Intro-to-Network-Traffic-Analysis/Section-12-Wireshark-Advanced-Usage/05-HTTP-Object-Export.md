# Recovering an HTTP object from a capture

[Classroom](README.md) | [Command reference](Command-Reference.md)

Choose File > Export Objects > HTTP in a saved synthetic capture. The object list may show frame number, host, content type, size and filename. Select a known benign object and save to a new private directory using a locally chosen safe filename. The export mechanism depends on protocol dissection and reassembly.

In the Section 3 fixture the HTTP response header declares Content-Length: 2 and the body is ASCII OK (hex 4f 4b). Do not confuse the entire TCP stream (request plus response headers) with the two-byte HTTP object. After exporting, use file type, size and SHA-256 verification, not a filename alone. On Linux: `file health-body.bin`, `wc -c < health-body.bin`, `sha256sum health-body.bin`. On Windows: `(Get-Item .\health-body.bin).Length`, `Get-FileHash -Algorithm SHA256 .\health-body.bin`.

HTTP chunked transfer coding, compression, redirects and multiple requests require additional decoder context. HTTPS usually hides application object content; decryption requires authorization and compatible session secrets/capture conditions, and is not guaranteed. Wireshark is not a general-purpose password cracker. Do not run or open unknown executables or active content exported from untrusted traffic. Use inert fixtures only for this lesson.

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
