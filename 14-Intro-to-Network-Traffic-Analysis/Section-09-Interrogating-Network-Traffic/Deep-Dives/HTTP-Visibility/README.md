# HTTP visibility and attribution

[Deep dives](../README.md)

HTTP/1.1 textual message syntax includes a request line (method, request target, HTTP version) or response status line, headers, and optional body. TCP segments may split or combine messages; packet text grep is not a protocol parser. TShark HTTP dissector can use stream reassembly; HTTP/2 uses binary frames and separate fields. TLS encrypts HTTP content, and QUIC/HTTP/3 uses UDP. Some handshake metadata remains visible in certain captures; Encrypted ClientHello may hide SNI. Without authorized keys/endpoint logs do not claim encrypted paths, statuses or banners. Status codes describe HTTP outcomes, not malware verdicts. A Server header can reflect a reverse proxy, be spoofed or suppressed. Confirm backend ownership and version via approved asset inventory and host logs rather than assuming the string is truthful.
