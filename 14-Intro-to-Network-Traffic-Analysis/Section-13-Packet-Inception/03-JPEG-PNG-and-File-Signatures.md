# Identify image evidence without assuming the file type

[Classroom](README.md) | [Reference](Command-Reference.md)

Filename extensions and Content-Type headers are assertions. JPEG data normally starts FF D8 (SOI); JFIF includes an APP0 segment whose identifier is 4A 46 49 46 00. Exif JPEG may not contain JFIF. PNG begins 89 50 4E 47 0D 0A 1A 0A and contains typed chunks including IHDR and IEND. A signature is a clue, not full structural validation.

`frame contains "JFIF"` searches packet bytes for a case-sensitive byte sequence, not reconstructed image objects. It can match unrelated text, miss a split marker or miss JPEGs without JFIF. `http.content_type contains "image/"` relies on decoded HTTP headers. Inspect Export Objects and validate the recovered bytes independently. For a known benign file, use `file`, length and hash; compare to a known reference, optionally validate dimensions with a safe image decoder. Do not load an unknown image in an unrestricted viewer during an investigation.

Our original fixture includes a 32×24 geometric JPEG (1112 bytes) and PNG (245 bytes). The JPEG has JFIF, the PNG has the correct PNG signature. Both are benign, independently created images with no hidden message.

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
