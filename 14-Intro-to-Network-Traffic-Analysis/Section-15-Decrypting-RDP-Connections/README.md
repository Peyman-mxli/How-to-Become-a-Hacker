# Section 15 classroom — Decrypting RDP Connections

[Module index](../README.md) | [Core lesson](../15-Decrypting-RDP-Connections.md)

Independent English-only teaching resources. Actual authorized Academy PCAPNG and key are not present, decryption unverified, exact assessment candidate privately supplied. The separate local TLS comparison uses its own generated ephemeral artifacts, not actual RDP or lab secrets.

1. [RDP architecture and negotiated security](01-RDP-Architecture-and-Security.md)
2. [Inspect transport and TLS before attempting decryption](02-Offline-PCAP-and-TLS-Inventory.md)
3. [Distinguish certificate, private key, session secret and forward secrecy](03-Certificates-Keys-and-Forward-Secrecy.md)
4. [Use only the supplied lab key in a private analyzer profile](04-Authorized-Wireshark-Key-Import.md)
5. [Analyze decrypted RDP evidence and account claims responsibly](05-RDP-Session-Direction-and-Account-Attribution.md)
6. [Investigate failures systematically and minimize secret exposure](06-Troubleshooting-and-Secret-Handling.md)
7. [Report decryption outcome, then preserve modern security](07-Defensive-Reporting-and-Encryption-Practice.md)
8. [Compare three TLS negotiations in an isolated local fixture](08-Optional-Offline-TLS-Comparison.md)

## Additional resources

- [Command reference](Command-Reference.md)
- [Actual learner evidence worksheet](Lab-Evidence.md)
- [Private offline TLS comparison generator](make_tls_comparison.py)
- [Eight-panel visual atlas](RDP-Decryption-Atlas.svg)
- [Three interactive offline views](RDP-Decryption-Interactive.html)
- [Separate worked examples](Extra-Examples/README.md)
- [Technical deep dives](Deep-Dives/README.md)
- [Original 60-mark exam](Review-and-Exam/Exam.md)
- [Explained model answers](Review-and-Exam/Answer-Key.md)

![RDP/TLS visual atlas](RDP-Decryption-Atlas.svg)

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
