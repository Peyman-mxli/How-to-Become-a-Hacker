# Report decryption outcome, then preserve modern security

[Classroom](README.md) | [Command reference](Command-Reference.md)

A defensible report separates before/after views, capture hash, time window and peer tuple, negotiated security mode/version/suite, reason key material was authorized, final decryption result, account claim and limitation. Use non-secret identifiers and restricted evidence references. Do not attach plaintext or key logs to a broad report; sharing is subject to authorized custody and classification. A positive RSA decryption demonstration indicates a compatibility property of that old capture, not all RDP sessions.

For defensive architecture use current supported TLS settings and modern ephemeral key exchange, enforce appropriate NLA and authorized access policies, verified server certificates, least privilege and monitoring. Protect server keys in managed stores with appropriate access controls, rotation and incident-response plan. If a real key is exposed, escalate to authorized incident lead and assess the scope and appropriate replacement/revocation under policy; do not change production based solely on the exercise. Forward secrecy reduces retrospective exposure from compromise of a long-term key, but endpoints or session secrets could still be compromised. Network telemetry and approved endpoint logging retain value without plaintext inspection.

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
