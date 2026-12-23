# Reproducible investigation and original offline practice

[Classroom](README.md) | [Reference](Command-Reference.md)

Use the independent [image fixture generator](make_image_fixture.py). Run `python3 make_image_fixture.py image-demo` (Windows `py -3 make_image_fixture.py image-demo`). Standard library only; output directory must be new. It creates a deterministic synthetic Ethernet/IPv4/TCP capture and reference JPEG/PNG. No sockets, no real accounts, no actual covert data. Images depict original geometric shapes. HTTP flows contain two GET image responses and one POST with an explicitly fictional non-authentication training event. The earlier [Section 3 fixture](../Section-03-Networking-Primer-Layers-5-7/README.md) provides separate FTP practice.

Open generated capture, note count, protocol hierarchy, three TCP conversations, GET/POST requests, 200 responses, advertised media types and server-header claim. Use JFIF search, follow streams and Export Objects > HTTP. Save JPEG and PNG to a different private folder, compare size, format and SHA-256 against the reference originals. The POST label is not an authentication record. Compare the filter results and note why a URI, media type, source IP and identity claim differ. Try the prior FTP fixture optionally, following its harmless text file data only.

Report: source/hash, collection time/interface, scope, filter, frame, stream, request/response and measured file bytes, candidate account identity vs corroboration. Recommended actions: investigate with authorized data, secure transport, disable unnecessary cleartext services and refine approved logging. Do not claim remediation was executed or proof of misconduct. Close exports and remove only your disposable training directory. See [Evidence worksheet](Lab-Evidence.md).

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

## Author-side verification — December 23, 2026

Python compilation, two deterministic generations and overwrite refusal passed. Generated original capture: 35 frames, 4694 bytes, SHA-256 `b4ac1cffd8d1384d0ca98fe57cbd354e32e7a4d07f266f1acf7bc8ab142175b5`. JPEG 1112 bytes SHA-256 `6035d689c2a4a716455ecc31c6274ff72d4803206260fdaa1d10b95020aa7fbd`; PNG 245 bytes SHA-256 `cc6549d65e12449bc872be48145343f36b47096bef0107a02cb4dd0908ddf17a`. An independent binary parser checked all record boundaries, IPv4/TCP checksums, bidirectional sequence/ACK arithmetic, three TCP connections, both response bodies matching their original image bytes, Content-Length, the benign event POST, and JFIF marker. Pillow independently verified both image structures and dimensions (32×24); only the author-side validator used Pillow, not the generator. Local links, eight SVG groups, JavaScript syntax and eight simulated-DOM assertions passed. Actual Wireshark/TShark analysis, GUI export and browser rendering were not tested. No actual Academy capture was supplied and no learner practice was performed.
