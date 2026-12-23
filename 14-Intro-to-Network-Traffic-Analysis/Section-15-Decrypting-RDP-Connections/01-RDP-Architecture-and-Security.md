# RDP architecture and negotiated security

[Classroom](README.md) | [Command reference](Command-Reference.md)

Remote Desktop Protocol delivers remote graphical desktop and input/output channels. Conventional RDP uses TCP port 3389 and may use UDP transports, alternative ports and gateways. A TCP port is a routing/transport hint, not proof of application decoding or human identity. Standard RDP security and Enhanced RDP Security differ; enhanced security can negotiate external security protocols such as TLS or CredSSP with Network Level Authentication (NLA). CredSSP utilizes a TLS-protected channel and further authentication mechanisms. Decoded TLS records do not necessarily mean every inner security layer or field is visible.

In the supplied training scenario a previous investigation captured RDP traffic between two hosts; a key file was supplied for an authorized offline exercise. Treat the scenario as narrative until actual PCAP and results available. Never obtain key material from real systems without permission or publish private keys. No live target is needed for the offline section. 

Security goals: confidentiality, integrity, server authentication and user authorization. TLS can provide confidentiality and integrity; certificate validation and negotiated modes matter; endpoint access controls remain separate. RDP encryption does not imply the underlying host is uncompromised. Use metadata and approved logs when application plaintext is unavailable.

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
