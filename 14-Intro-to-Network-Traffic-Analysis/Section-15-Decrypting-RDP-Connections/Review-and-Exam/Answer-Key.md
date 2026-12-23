# Explained model answers and marking rubric

[Exam](Exam.md) | [Classroom](../README.md)

Maximum 60; suggested independent review threshold 48 (80%). Give partial credit for supported equivalent reasoning.

## Question 1

An empty rdp display filter accompanies TCP traffic on 3389. Explain what can be observed and what remains unknown.

Port flow and transport metadata (2); decoded application may be encrypted/missing context (2); no login or content proof (1).

## Question 2

A public X.509 certificate is received. Can a private key be extracted from the certificate alone? Explain.

No (2); certificate has public key/identity/signature (2); a container that actually includes private key differs (1).

## Question 3

A full TLS 1.2 handshake uses static RSA transport and matching server key exists. Is decryption guaranteed?

May work subject to compatible cipher and matching key (2); full non-resumed handshake and sufficient capture (2); validate analyzer result (1).

## Question 4

TLS 1.2 ECDHE_RSA uses RSA certificate. Why is its private key not sufficient?

RSA authentication differs from exchange (2); ephemeral secrets establish traffic keys (2); correct session secrets needed (1).

## Question 5

Does TLS 1.3 support static RSA key transport? Explain implication.

No (2); TLS 1.3 may authenticate using RSA signatures (1); long-term private key alone cannot recover session traffic (2).

## Question 6

What is forward secrecy and one limitation?

Protect historical sessions from later long-term key exposure under ephemeral assumptions (3); live session secrets/endpoints may be compromised (2).

## Question 7

Why should handshake negotiation be inspected instead of only a TLS 1.3 record's legacy version?

Legacy version can be compatibility value (2); supported_versions and actual negotiated suite indicate version (2); record context matters (1).

## Question 8

You added a private key in Wireshark, but no decoded RDP appears. Give three legitimate checks.

Any three relevant: exchange version, key match, handshake completeness, reassembly/decoder, resumed session, inner layer format (up to 4); no weakening server (1).

## Question 9

Why might Follow TCP Stream show encrypted bytes even after TLS settings are configured?

TCP transports encrypted record bytes (2); use supported TLS/decrypted layer view (2); successful decryption must be independently verified (1).

## Question 10

A decrypted account label appears. Does it prove the human operator?

No (1); claim versus successful logon and account identity (2); correlate session, audit and device context (2).

## Question 11

Explain handling of a generated training keylog and real incident keylog.

Both sensitive, private storage and access (2); no public repository/debug leak (2); test cleanup versus approved real retention (1).

## Question 12

Write a concise evidence record for authorized TLS decryption.

Source/hash/time (1); tuple/frame (1); version/cipher/material provenance (1); verified result (1); limitations and sensitive handling (1).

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
