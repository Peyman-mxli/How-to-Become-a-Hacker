# Section 12 — Wireshark Advanced Usage

[Module index](README.md) | [Expanded classroom](Section-12-Wireshark-Advanced-Usage/README.md)

## Objectives and prerequisites

Build on packet capture, display filters, protocol layers, TCP handshakes and FTP/HTTP lessons. Analyze an existing authorized PCAP using free Wireshark; optional exercises use Python and a previously generated synthetic fixture. No real network capture is required.

- Use the Statistics menu to inventory endpoints, conversations, protocol hierarchy and top talkers.
- Use the Analyze menu to prepare filters, inspect expert information and follow streams.
- Explain TCP sequence ranges, reassembly, separate directional byte streams, and missing packet caveats.
- Recover known benign HTTP objects and distinguish encrypted traffic from visible content.
- Correlate FTP control and data connections (active/passive), then validate a synthetic file by length and hash.

## Workflow

1. Record authorized capture source and hash. Open in Wireshark. Inventory protocol hierarchy and conversations; record filter scope.
2. Find the conversation of interest and follow a stream. Inspect TCP handshake when available and the payload in each direction. Remember stream indices depend on the capture.
3. For clear HTTP, use File > Export Objects > HTTP if the required object bytes are present; choose a safe output filename.
4. For FTP, examine control commands and negotiated data endpoint; follow the separate data stream, choose the correct direction, and compare raw bytes against expected content.
5. Record size, SHA-256, frame references and caveats. A successful protocol reply or an expert warning alone is insufficient to prove a security conclusion.

Port 21 is FTP control. Port 20 is conventional active-mode data, while passive mode uses negotiated ports. Display filters match decoded fields or numeric transport ports depending on expression. TLS content usually requires authorized decryption material; packet analyzers do not automatically crack passwords. Whole-conversation visibility is preferable, but only the relevant complete payload and necessary decoding context are required for object recovery. Do not publish sensitive data or execute recovered untrusted files.

## Learning resources

Eight technical chapters, command reference, eight-panel atlas, three offline interactive views, five separate worked-example folders, three deep dives, and a 12-question independent exam with explained answers are linked from the [classroom](Section-12-Wireshark-Advanced-Usage/README.md).

Five supplied conceptual assessment candidates were checked against Wireshark documentation; exact answers delivered privately. Available question XP 200 and section XP 20; acceptance and earned XP not audited. No separate mandatory practical supplied. Earlier lab evidence remains pending.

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
