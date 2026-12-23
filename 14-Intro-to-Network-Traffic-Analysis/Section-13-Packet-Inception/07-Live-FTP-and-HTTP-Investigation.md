# Analyze authorized live traffic and account attribution carefully

[Classroom](README.md) | [Reference](Command-Reference.md)

Restrict analysis to the two assigned lab hosts. In the private workspace use `ip.addr == <client> && ip.addr == <peer>` with real authorized IPv4 addresses. With actual addresses substituted, this matches either direction between both hosts. For client-originated TCP, use `ip.src == <client> && tcp`. Start by identifying conversations, endpoints, protocol counts and timing; then inspect relevant HTTP and FTP protocol data, without collecting or distributing passwords.

FTP uses separate control and data connections. The field `ftp.request.command` indicates decoded commands; `ftp.request.command == "RETR"` identifies download requests and `STOR` identifies uploads. Correlate control replies and negotiated data endpoint with the appropriate separate data connection. Use `ftp-data` if recognized. For known benign authorized data only, follow the selected data stream, choose correct direction and raw save, then compare size/hash. Active and passive data port selection differs; port 21 alone is control. FTP control may include cleartext account metadata; a successful login reply supports an account-session inference, not human identity.

For HTTP, compare requests by method, investigate response status and server header (`http.server`), and follow the relevant streams; server software headers may be missing, altered or proxy-provided. Distinguish account label observed in a relevant authorized message from the person operating the client. Preserve only minimum non-secret identity evidence with frame reference and recommended corroboration, not credentials or raw authorization headers. Any live lab filename, account identifier, server application, protocol counts and request frequencies remain unverified until learner capture is provided.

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
