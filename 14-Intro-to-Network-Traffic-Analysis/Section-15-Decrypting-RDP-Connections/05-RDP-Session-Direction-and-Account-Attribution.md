# Analyze decrypted RDP evidence and account claims responsibly

[Classroom](README.md) | [Command reference](Command-Reference.md)

Before decryption, identify TCP handshake direction and server service port; use flow tuple and frame/time references. After successful authorized decryption, apply the decoded RDP filter and inspect relevant dissection fields, channel/PDU type and metadata. RDP may include layers such as TPKT/X.224, MCS, TLS and CredSSP; decoded protocol names vary by negotiation and dissector. Follow TLS/application stream where supported rather than expecting Follow TCP Stream to magically display encrypted bytes as plaintext. Many RDP messages are binary PDUs; general HTTP file-export functionality does not guarantee arbitrary RDP object recovery.

The training question asks for a user-account identifier in a provided sample. Record only the relevant non-secret account label and supporting frame/stream reference within the private workspace; don't collect passwords, authentication tokens or screen contents unnecessarily. A client-provided account claim, successful authentication, session access and identity of human operator are different evidence levels. Correlate with approved host logs (successful logon 4624, appropriate type and session data), source device, time and change authorization when available. Some RDP data remains protected by inner layers even after TLS decryption; do not claim unseen information. If unable to identify account metadata, note pending evidence and seek authorized source.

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
