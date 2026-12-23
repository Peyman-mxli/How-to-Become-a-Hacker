# Section 13 — Packet Inception: Dissecting Network Traffic With Wireshark

[Module index](README.md) | [Expanded classroom](Section-13-Packet-Inception/README.md)

## Learning goals

Perform a defensible investigation of cleartext HTTP image transfers and an authorized live lab segment. Open the given capture, inspect traffic and conversation metadata, select HTTP display filters, follow TCP conversations, identify candidate image formats, export complete objects and verify evidence. In the live lab connect through authorized Academy VPN/RDP or Pwnbox, select the designated remote interface, capture for a bounded period, analyze the designated client/peer TCP, HTTP and FTP conversations, correlate control/data streams and document minimal relevant account evidence. Do not identify a human operator solely from a packet.

The supplied course describes around 1171 frames and fewer than 20 decoded HTTP frames in its offline PCAP, but this count has not been independently observed. A 200 response shows application success, not a TCP ACK; JFIF is a subset/marker of JPEG data, not a universal image identifier. File extraction requires complete necessary content and decoder context; an image file is not evidence of hidden messages by itself. Preserve hashes and distinguish file transfer from separate forensic confirmation. FTP data channels may use negotiated ports and HTTP server headers are claims, not verified software inventory.

## Progress

Two independently corroborated private course answer candidates; 80 available question XP +20 section XP. Actual confirmation of answers and offline/live practice pending (0/5 local evidence phases, not an official task count). See [worksheet](Section-13-Packet-Inception/Lab-Evidence.md). Do not publish restricted assessment answers, credentials, temporary endpoints, or capture objects. The separate original local fixture does not reproduce the actual Academy evidence. 

## References

- [Wireshark capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Wireshark display filter manual](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Export objects](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html)
- [FTP protocol and dynamic ports](https://wiki.wireshark.org/FTP)
- [JFIF format specification](https://www.w3.org/Graphics/JPEG/jfif.pdf)
- [PNG specification](https://www.w3.org/TR/png-3/)
- [HTTP semantics RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
- [NIST incident response recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
