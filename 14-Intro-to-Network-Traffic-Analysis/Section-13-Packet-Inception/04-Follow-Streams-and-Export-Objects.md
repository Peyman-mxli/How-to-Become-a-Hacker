# Reassemble, export and validate HTTP objects

[Classroom](README.md) | [Reference](Command-Reference.md)

Select a response packet and choose Follow > TCP Stream. Use the stream view to check URI/request and status/response, then close the dialog. A display filter selecting TCP stream can show all constituent packets, including ACKs that were not visible under HTTP. Do not save a whole bidirectional stream as an image; it includes HTTP framing and other bytes.

Choose File > Export Objects > HTTP. Identify candidate rows using packet number, host, content type, filename and size; select one at a time and save to a privately chosen local filename. Do not trust remote filenames as paths. Export Objects depends on successful dissection and reassembly. Relevant complete payload and decoding context are required; a complete handshake is helpful but not always required. Content-Length, chunked encoding, compression, packet loss, truncation and encryption can affect extraction.

Record an object manifest: input PCAP hash, request URI, response frame, stream index, responder, local name, length, SHA-256, and observed type. The expected image hash is a comparison reference, not observed evidence until a successful export is measured. Don't execute recovered files or publish real capture content.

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
