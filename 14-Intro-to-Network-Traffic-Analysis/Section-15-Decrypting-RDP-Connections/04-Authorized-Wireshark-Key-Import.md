# Use only the supplied lab key in a private analyzer profile

[Classroom](README.md) | [Command reference](Command-Reference.md)

Scope: offline analysis of the actual authorized training artifact and its supplied server.key only. First verify capture metadata and check the negotiation prerequisites in chapter 3. If the key is supplied as a private key already, no key acquisition or extraction is needed. Ensure file source and permissions are appropriate; do not paste contents or secrets into chats, screenshots, commits, logs or public profiles.

Wireshark's menus vary. Current user guide exposes Preferences > RSA Keys; older versions include Edit > Preferences > Protocols > TLS > RSA keys list (deprecated). With the authorized training key, select the appropriate RSA key entry. If the older dialog requests IP/port/protocol, specify the actual server tuple from the training PCAP, conventional port 3389 when observed, and tpkt where supported or as specified by the lab. The provided course addresses are artifact-specific and should not be generalized to another capture. Select local supplied key file; apply changes, reopen or redisect the working capture. TCP subdissector reassembly may be required. Do not alter the original file.

Successful decryption is conditional: check previously opaque packets for supported decoded TLS/application fields and compare before/after filters. A configuration entry alone is not evidence of success. Modern TLS session-key-log method is a different input; without compatible secrets, report limitation instead of trying unrelated keys or weakening server settings. Clean up the dedicated private profile/path references according to evidence retention policy. Do not export key material or decrypted sensitive traffic.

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
