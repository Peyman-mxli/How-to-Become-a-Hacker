# Advanced Wireshark command and filter reference

[Classroom](README.md)

Display filters run after capture/dissection; they do not change the saved file. Capture BPF syntax is different. All commands below are for an existing private synthetic file.

| Expression | Tokens and intent |
|---|---|
| `tcp.stream eq 0` | tcp.stream = capture-local stream index; eq = equality; 0 = selected index. |
| `tcp.stream == 0 && tcp.len > 0` | == equality; && requires both; TCP payload length greater than zero. |
| `http.request` | field existence checks decoded HTTP requests. |
| `http.response.code == 200` | decoded response status equals 200. |
| `ftp.request.command` | decoded control command field exists. |
| `ftp.request.command == "RETR"` | exact command string comparison. |
| `ftp-data` | decoded FTP data protocol present, not a numeric port rule. |
| `tcp.port == 50000` | either endpoint uses the fixture's negotiated port. |
| `tcp.analysis.retransmission` | heuristic analysis field exists; not proof of loss cause. |
| `frame.cap_len < frame.len` | captured byte count smaller than reported original length. |

```bash
tshark -r demo-output/web-ftp.pcap -q -z io,phs
tshark -r demo-output/web-ftp.pcap -q -z conv,tcp
tshark -r demo-output/web-ftp.pcap -Y 'ftp.request.command' -T fields -e frame.number -e ftp.request.command
tshark -r demo-output/web-ftp.pcap -q -z follow,tcp,ascii,0
```

- tshark: Wireshark command-line analyzer; -r: read an existing capture; -q: suppress ordinary packet-by-packet display; -z: statistics/follow request; io,phs: protocol hierarchy; conv,tcp: TCP conversations; follow,tcp,ascii,0: ASCII stream view of index 0, not raw file export.
- -Y: display filter; -T fields: selected field output; -e: one field, repeated for multiple columns. Single quotes protect filter expressions in POSIX shells. PowerShell also accepts these single-quoted literals.
- Before use: `tshark --version` and `tshark -z help`. Field availability and stats options can vary. Windows may require a complete executable path or GUI instead; offline reads normally require only file access.
- `python3 expected_payloads.py expected`: standard-library generator, expected is a new directory; `sha256sum expected/*` calculates Linux comparison hashes. In PowerShell use `Get-FileHash -Algorithm SHA256 .\expected\*`. Hash equality checks identical bytes, not provenance.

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
