# Inspect transport and TLS before attempting decryption

[Classroom](README.md) | [Command reference](Command-Reference.md)

Obtain RDP-analysis.zip from the course's actual private optional resources. Inspect archive entries, extract intended rdp.pcapng and supplied server.key into an access-restricted workspace. Preserve original capture hash, source, UTC time range and permissions. Do not share the key, copy it into a repository, or execute unrelated archive content. Open a working copy in Wireshark and record total frames before filtering.

Start with `rdp`, a decoded protocol filter that may show no packets when encrypted content is unavailable or decoding context missing. Then `tcp.port == 3389` for either transport endpoint, `tls && tcp.port == 3389` for decoded TLS on that port. Identify initial SYN and follow corresponding TCP conversations. `tcp.flags.syn == 1 && tcp.flags.ack == 0` helps locate initial TCP connection attempts; capture may begin midstream, so direction may require other evidence. Inspect handshake, protocol version/cipher and presence of relevant key establishment messages. In TLS 1.3 the legacy version field can appear as 0x0303, so check supported_versions and negotiated settings rather than just record header. TCP established is not proof of authenticated RDP session.

If capture is truncated, missing the opening handshake or incomplete due to asymmetric observation, decryption may fail. Record capture point, snaplen and drops when available, frame references and stream index. Do not assume course screenshot IPs equal your live target; artifact-specific addresses are determined from supplied PCAP.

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
