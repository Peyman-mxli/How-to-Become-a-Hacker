# Byte signatures and HTTP reconstruction

[Deep dives](../README.md) | [Classroom](../../README.md)

SOI FF D8 is a common JPEG beginning; JFIF requires an APP0 identifier, while Exif might use APP1. A PNG signature is eight bytes. Extension/MIME indication and actual bytes are different layers. A frame-level string search can miss split sequences; TCP reassembly and HTTP framing are needed for complete object recovery. Content-Length describes body length in applicable HTTP responses, not frame count or whole-stream size. Chunked/compressed/encrypted traffic and missing bytes complicate conclusions. A hash demonstrates matching byte strings, not absence of hidden content.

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
