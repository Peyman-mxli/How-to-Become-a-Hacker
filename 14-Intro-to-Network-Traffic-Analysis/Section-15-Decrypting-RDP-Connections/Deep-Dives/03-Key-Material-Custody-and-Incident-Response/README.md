# Protect forensic secrets and document authorization

[Deep dives](../README.md) | [Classroom](../../README.md)

Public certificates, long-term private keys and per-session traffic secret logs have different sensitivity. A PKCS#12 container can include private key material; ordinary public X.509 does not. PCAPNG may embed decryption secrets. Debug logs and decoded payloads can also contain confidential data. Restrict access, preserve official custody, record artifact provenance without copying key contents into reports and revoke access at case closure. Dispose of locally generated test keys only when no longer needed. Real incident evidence must follow policy, approved retention and secure transfer. Never publish live lab keys, plaintext credentials, tokens or unredacted decrypted account material.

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
