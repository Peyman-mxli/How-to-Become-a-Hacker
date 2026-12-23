# Open and preserve an authorized PCAP

[Classroom](README.md) | [Reference](Command-Reference.md)

The first source task uses a previously collected cleartext web capture. Obtain the original ZIP from the authorized training portal, not random third-party downloads. Extract only intended capture files to a private directory. Inspect filenames and archive size before extraction; avoid opening unrelated files or publishing the capture.

Record the original archive and capture filename, SHA-256, timestamps (UTC), acquisition source, analyzer version and case identifier. On Linux use `sha256sum capture.pcap`; on Windows PowerShell `Get-FileHash -Algorithm SHA256 .\capture.pcap`. Hashing identifies exact bytes; it does not establish legitimacy or provenance by itself. Work on a copy. In Wireshark choose File > Open. Capture File Properties gives counts, size and duration. Note the source describes approximately 1171 packets and fewer than 20 decoded HTTP packets; these are reported expectations, not observed results. Confirm actual counts from the supplied file, including whether a display filter is active.

The lab includes offline and live portions. Do not claim either until evidence exists. The optional original local image fixture in this classroom is independent and safe to regenerate; it is not the Academy file.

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
