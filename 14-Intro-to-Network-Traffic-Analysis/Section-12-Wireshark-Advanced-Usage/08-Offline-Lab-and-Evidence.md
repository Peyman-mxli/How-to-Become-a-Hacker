# Optional offline lab and reporting

[Classroom](README.md) | [Command reference](Command-Reference.md)

Prerequisites: free Wireshark, Python 3 and a private disposable directory. No Pwnbox, network socket, administrator access or actual capture required. Download [Section 3 fixture generator](../Section-03-Networking-Primer-Layers-5-7/make-application-fixtures.py) and this section's [expected-payload script](expected_payloads.py) to that directory.

Run `python3 make-application-fixtures.py demo-output` (Windows: `py -3 make-application-fixtures.py demo-output`). The directory must not already exist. The original deterministic capture has 67 frames and 5445 file bytes; SHA-256: 20c0548d439851404555e27f98683aa5fd6df8216cf998d46ab4f6b898d33a46.

Run `python3 expected_payloads.py expected` to generate two benign comparison files in another new directory. Open demo-output/web-ftp.pcap in Wireshark, inventory protocol hierarchy/conversations and follow HTTP and FTP control/data separately; compare with chapters 1–7. Export HTTP body and FTP data into a third private directory. Verify recovered lengths (HTTP 2, FTP 7), hashes and bytes against expected files. An independent expected file is a comparison reference, not the result of analyzing the capture.

Evidence worksheet:
- Capture source, permitted scope and SHA-256; date/time and analyzer version.
- Unfiltered frames; applied display filter; observed conversation tuple and frame numbers.
- Transfer command or HTTP response indicator; selected stream index and direction.
- Length, hash, type of recovered object; gap/truncation caveats.
- Findings versus hypotheses; distinguish expected fixture results from actual tool observations.

Optional cleanup: close Wireshark, remove only your disposable training directory after retaining desired hash notes. No actual HTB assessment artifact, real credential or network connection is used. No learner practice is claimed.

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

## Author-side verification — December 23, 2026

Both Python files compiled; the reused generator independently recreated 67 frames / 5445 bytes with the documented SHA-256. A small independent parser inspected Ethernet/IPv4/TCP and verified the three connections, control RETR and passive port, and both reconstructed fixture payloads. Comparison file hashes: HTTP `565339bc4d33d72817b583024112eb7f5cdf3e5eef0252d6ec1b9c9a94e12bb3`; FTP `aaf9ff488e0767da5ea1d56118e6f65a16c5633b0cefc1fa089bd3ab1810613d`. Existing output directory refusal verified. Local links, eight SVG groups, JavaScript syntax and eight simulated-DOM assertions passed. Actual Wireshark/TShark execution and browser rendering not tested; export instructions remain expected, not observed. No learner-side exercise completed.
