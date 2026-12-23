# Distinguish certificate, private key, session secret and forward secrecy

[Classroom](README.md) | [Command reference](Command-Reference.md)

A typical X.509 certificate binds an identity to a public key and signature; its corresponding private key remains separate. OpenSSL can inspect certificates and can extract a private key from a properly authorized container that actually includes one (e.g., PKCS#12); a normal public certificate alone does not contain or reveal the private key. The source statement about deriving a key from a certificate needs this qualification.

Classic TLS 1.2 RSA key exchange encrypts the premaster secret to the server public key. Given matching server private key, full non-resumed handshake and compatible key exchange, a passive authorized analyst may recover session secrets. If the suite uses (EC)DHE, the server RSA key generally authenticates ephemeral exchange, not the traffic secret. Later exposure of the long-term key cannot reconstruct those ephemeral session secrets by itself. TLS 1.3 removes static RSA key exchange; RSA certificate signatures may still authenticate the handshake but do not supply past traffic keys. Forward secrecy depends on actual negotiated exchange and safe destruction of ephemeral secrets. With authorized per-session keylog material, Wireshark can support compatible modern TLS decryption, but complete context and supported implementations are still needed.

| Negotiation | Matching RSA server key alone | Correct authorized session keylog |
|---|---|---|
| TLS 1.2 static RSA, full handshake | May work | May work |
| TLS 1.2 ECDHE_RSA | Insufficient | May work |
| TLS 1.3 | Insufficient | May work |

An RSA certificate does not imply RSA key transport. Never enable obsolete suites in production to facilitate analysis.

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
