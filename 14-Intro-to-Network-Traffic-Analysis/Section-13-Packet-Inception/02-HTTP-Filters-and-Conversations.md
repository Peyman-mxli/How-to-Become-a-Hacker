# Filter HTTP traffic without confusing ports and protocols

[Classroom](README.md) | [Reference](Command-Reference.md)

Start with an unfiltered view, Statistics > Protocol Hierarchy, then Conversations. Use `http` to show recognized HTTP protocol frames. `tcp.port == 80` matches both directions on numeric port 80 even when HTTP is not decoded. Combine `http && tcp.port == 80` only if that port is required. Use `http.request.method == "GET"` for GET requests and `http.response.code == 200` for successful response messages. A 200 status is application-level success, not a TCP acknowledgment or proof all content reached the capture.

Use `http.content_type contains "image/"` to identify advertised media type; a server can mislabel the body. Request and response might occur in different packets but same stream. Follow a response's TCP stream to correlate request URI, response headers and body. Note a single stream may include several requests, and an HTTP packet counter may omit pure TCP ACK frames. HTTP/2, HTTP/3, nonstandard ports, TLS and incomplete dissector context affect visibility.

The sample fixture deliberately uses distinct requests over three separate TCP connections. Compare the unfiltered TCP frames against the HTTP display selection; report actual tool counts rather than assuming fixture packet counts equal decoded HTTP message counts.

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
