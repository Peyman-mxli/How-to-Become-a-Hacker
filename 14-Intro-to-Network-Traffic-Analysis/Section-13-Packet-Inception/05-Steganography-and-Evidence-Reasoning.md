# Distinguish image transfer from hidden-data evidence

[Classroom](README.md) | [Reference](Command-Reference.md)

Steganography conceals information inside other data; encryption protects meaning and may be used independently. A JPEG transfer, an unusual image size, or a file extension by itself does not identify covert content. A valid image can contain benign metadata, thumbnails or extra application segments; compression differences and resolution impact size. Packet-level evidence can establish observed transfer and content bytes, but cannot prove human intent, hidden data or actual possession by a named person.

Separate hypothesis from observation. Preserve the recovered file and its hash. Document provenance, examine format/metadata in a controlled environment, compare known clean references if available, and escalate to an authorized forensic specialist when evidence supports the hypothesis. Correlate endpoint logs, access records and approved investigation policy. Do not provide a method for concealing or exfiltrating information; this is a defensive evidence-handling lesson. The course's scenario reports a subsequent manager confirmation of covert transfer, which is part of the fictional scenario, not a finding independently made by the learner.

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
