# Section 15 — Decrypting RDP Connections

[Module index](README.md) | [Expanded classroom](Section-15-Decrypting-RDP-Connections/README.md)

## Objectives
Open actual authorized RDP-analysis.zip/rdp.pcapng offline, preserve its hash, examine RDP and conventional transport-port filters, identify client/server and TLS negotiation, then use only the supplied compatible lab key with the appropriate Wireshark RSA key preference and reassembly. Verify decoded protocol fields, analyze relevant account label privately, distinguish account from operator identity, and record findings and limitations.

Correct source simplifications: a public X.509 certificate alone never contains the corresponding private key. A matching RSA server key can enable compatible non-resumed SSL/TLS through TLS 1.2 static RSA with complete handshake context, not ECDHE or TLS 1.3. Authorized matching per-session secrets can enable supported modern TLS decryption. The RSA Keys menu differs by Wireshark version (legacy TLS RSA keys list deprecated). TLS decryption does not guarantee all inner RDP/CredSSP messages decode or object extraction succeeds. TCP port 3389 alone does not prove authenticated RDP. Never weaken live security to decrypt traffic or disclose key material.

One private assessment candidate corroborated by two matching public walkthroughs, capitalization variant noted; 40 available question XP +20 section XP, actual acceptance not verified. Actual PCAPNG, supplied key and five local evidence phases pending; no live instance required for offline task. See [evidence worksheet](Section-15-Decrypting-RDP-Connections/Lab-Evidence.md). A separate original in-memory TLS comparator provides optional private offline practice with synthetic HTTP traffic, no RDP session or live secrets. This concludes documentation of 15/15 sections, not verified HTB completion.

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
