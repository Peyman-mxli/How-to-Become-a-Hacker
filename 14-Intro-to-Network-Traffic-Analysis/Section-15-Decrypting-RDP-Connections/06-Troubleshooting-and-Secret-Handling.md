# Investigate failures systematically and minimize secret exposure

[Classroom](README.md) | [Command reference](Command-Reference.md)

If rdp filter remains empty, check that the source PCAP is correct, total frames visible, TCP service conversation established, relevant handshake captured and TLS decoded. Inspect negotiated cipher exchange, not just certificate type. For static RSA check matching server private key, compatible protocol, full ClientKeyExchange message, non-resumed session and key format; for ECDHE/TLS 1.3 authorized traffic-secret/keylog context is needed. Check analyzer version, reassembly preferences and protocol association. A parser failure, missing frame, session resumption or unsupported inner security protocol may remain. Do not weaken a live server, search unrelated key stores or attempt brute-force recovery.

Treat PCAP, private key files, traffic secrets, decrypted objects and any analyzer debug logs as sensitive. Keep them in a private folder with minimal access; do not append key material to command history or upload to public services. Prefer provenance records and public certificate fingerprint to private-key contents. TLS debug logging can include secrets; avoid enabling it casually. PCAPNG may contain a Decryption Secrets Block (DSB), so even a capture with no separate keylog must be handled carefully; do not embed or export secrets as part of public lessons. Remove only locally created disposable secrets after practice, following retention requirements for genuine evidence. Public portfolio includes only original generator source, not generated secret files.

## Authoritative references

- [Wireshark TLS decryption methods and limitations](https://wiki.wireshark.org/TLS)
- [Wireshark User's Guide: preferences and session secrets](https://www.wireshark.org/docs/wsug_html/)
- [Wireshark TLS filter fields](https://www.wireshark.org/docs/dfref/t/tls.html)
- [Wireshark RDP filter fields](https://www.wireshark.org/docs/dfref/r/rdp.html)
- [Microsoft Enhanced RDP Security](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-rdpbcgr/592a0337-dc91-4de3-a901-e1829665291d)
- [Microsoft RDP external security protocols](https://learn.microsoft.com/en-us/openspecs/windows_protocols/MS-RDPBCGR/422e59a0-98c8-4a28-af9f-235a572b6e4d)
- [Microsoft CredSSP relationship to TLS](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-cssp/78e0d50f-5a99-45e8-9f8b-d8a2bd67d4eb)
- [RFC 8446: TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html)
- [RFC 5246: TLS 1.2](https://www.rfc-editor.org/rfc/rfc5246.html)
- [OpenSSL X.509 certificate documentation](https://docs.openssl.org/3.0/man1/openssl-x509/)
- [OpenSSL PKCS#12 documentation](https://docs.openssl.org/3.0/man1/openssl-pkcs12/)
- [Python ssl documentation](https://docs.python.org/3/library/ssl.html)
- [Microsoft successful logon event 4624](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624)
