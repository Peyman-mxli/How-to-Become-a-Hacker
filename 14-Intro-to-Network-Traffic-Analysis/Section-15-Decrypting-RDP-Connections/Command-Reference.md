# RDP and TLS analysis reference

[Classroom](README.md)

| Display filter | Meaning |
|---|---|
| `rdp` | Decoded RDP fields; may be absent before compatible decryption. |
| `tcp.port == 3389` | Either TCP endpoint uses conventional RDP port. |
| `tls && tcp.port == 3389` | Recognized TLS on that conventional port. |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Initial SYN candidate, not proof captured entire handshake. |
| `tls.handshake.type == 1` | Decoded TLS ClientHello. |
| `tls.handshake.type == 2` | Decoded TLS ServerHello. |
| `tls.handshake.ciphersuite` | Cipher suite field presence. |
| `tcp.stream eq 0` | Capture-local stream index; verify before use. |
| `frame.cap_len < frame.len` | Captured length shorter than reported length. |

```bash
sha256sum rdp.pcapng
capinfos -c rdp.pcapng
tshark -r rdp.pcapng -q -z conv,tcp
tshark -r rdp.pcapng -Y 'tls.handshake.type == 2' -T fields -e frame.number -e tls.handshake.version -e tls.handshake.ciphersuite
python3 make_tls_comparison.py tls-demo
```

sha256sum hashing; capinfos -c total packet count; tshark -r file read, -q suppress default packet list, -z conv,tcp conversation statistics, -Y display filter, -T fields selected metadata, -e each named field. The ServerHello legacy version field alone may not identify TLS 1.3; inspect supported_versions in analyzer details. Python creates a private disposable comparison output directory, not actual Academy PCAP. Windows hashes via Get-FileHash -Algorithm SHA256 .\rdp.pcapng; `openssl version` checks CLI version. Read installed Wireshark help and use a temporary private RSA Keys profile or keylog settings only for matching authorized local material; no secrets in commands/logs. Packet content does not become decrypted through a TCP port filter alone.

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
