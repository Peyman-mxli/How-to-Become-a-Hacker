# Compare three TLS negotiations in an isolated local fixture

[Classroom](README.md) | [Command reference](Command-Reference.md)

Free optional lab: Python 3 with its standard ssl module and OpenSSL CLI. Use a private disposable directory outside your Git working tree. Download [make_tls_comparison.py](make_tls_comparison.py). Run `python3 make_tls_comparison.py tls-demo` (Windows `py -3 make_tls_comparison.py tls-demo` with OpenSSL installed). Destination must be new. The script creates one synthetic PCAP for each locally negotiated TLS mode if supported: TLS 1.2 RSA key transport, TLS 1.2 ECDHE_RSA and TLS 1.3. Each has real in-memory TLS records packaged into original synthetic Ethernet/IPv4/TCP frames on port 443; HTTP payload is harmless. There is NO RDP implementation, live socket, real credential, remote target or attack. RSA static negotiation is explicitly isolated educational legacy configuration; never enable it on production. If the build rejects a mode, script marks UNSUPPORTED rather than claiming it worked.

Only ephemeral locally generated server key/certificate and per-session keylogs belong to the private output directory. Keep that directory private and never commit it. The generator uses verified local server hostname/certificate trust, tests both application directions and orderly TLS close. Cipher selection and hashes vary due to cryptographic randomness. Read non-secret summary.json for version/cipher, frame count and status. Open each resulting PCAP offline: first view TLS without secrets; compare static RSA using only the lab-generated matching server key where supported, then use each matching generated keylog for its sample, under Wireshark settings and compatible reassembly. Use decoded HTTP fields, not RDP, for this comparator. Expected: static RSA may be reconstructed with server key/full handshake; ECDHE and TLS 1.3 need actual per-session secrets. Do not assert GUI success until tested. Record after-view and caveats. Close the private analyzer profile and delete your disposable generated directory when no longer needed, under your retention policy. This is independent of RDP-analysis.zip and cannot answer the actual Academy question.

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

## Author-side verification — December 23, 2026

OpenSSL 3.5.10 / Python SSL negotiated all three isolated test modes: TLS 1.2 AES128-GCM-SHA256 (23 frames, 3403 bytes in tested run), TLS 1.2 ECDHE-RSA-AES128-GCM-SHA256 (25 frames, 3661 bytes), TLS 1.3 TLS_AES_256_GCM_SHA384 (27 frames, 6244 bytes). Cryptographic randomness means hashes and lengths can vary. Verified trusted hostname/certificate and full non-resumed handshake, both benign HTTP directions, TLS close_notify/connection teardown, and generated keylog label types. Independent packet parser verified full capture records, IPv4/TCP checksums, sequence/ACKs, TLS record boundaries, PCAP hashes and absence of HTTP plaintext markers in encrypted frame bytes; first parser test caught missing frame writes, corrected before publishing and reran full checks successfully. POSIX permissions 0700 for private directory, 0600 key and keylogs checked; certificate contained no private key, separate generated key did; existing-directory refusal passed. All disposable author-side generated key/capture directories removed. Local links, eight SVG groups, JavaScript syntax and eight simulated-DOM assertions passed. No Wireshark/TShark/capinfos or actual GUI/private key import/decryption of an external capture tested; in-memory application exchange was verified, Wireshark instructions remain expected. No live sockets, actual RDP sessions or learner artifacts.
