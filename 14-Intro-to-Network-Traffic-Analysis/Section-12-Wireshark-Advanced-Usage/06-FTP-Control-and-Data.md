# FTP control and data are separate

[Classroom](README.md) | [Command reference](Command-Reference.md)

FTP uses a TCP control channel, conventionally server port 21, to issue commands and receive replies. File bytes travel over a separate connection. Conventional active FTP may use server port 20 for data; passive FTP negotiates a server-side port and the client connects to it. Therefore a port-20-only rule is not a reliable way to identify all FTP data.

| Filter | Meaning |
|---|---|
| ftp | Recognized FTP control protocol |
| ftp.request.command | Field exists in a decoded command |
| ftp.request.command == "RETR" | Requests for a download |
| ftp-data | Recognized FTP data protocol |
| tcp.port == 21 | Either TCP endpoint uses numeric port 21 |

Sample fictional control exchange: TYPE I requests binary transfer mode; PASV asks for a passive listener; 227 reports (192,0,2,20,195,80); port = 195 × 256 + 80 = 50000; RETR public.txt requests the file; 150 indicates opening transfer; 226 indicates transfer completion according to the server. Correlate the separately established data connection and sequence bytes. The server reply alone is not proof the complete object was observed in the PCAP.

Plain FTP is not encrypted; use approved secure alternatives such as SFTP (SSH-based, different protocol) or FTPS (FTP over TLS) where applicable. Treat control content as potentially sensitive: never share login data or attach real capture files to a public repository.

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
