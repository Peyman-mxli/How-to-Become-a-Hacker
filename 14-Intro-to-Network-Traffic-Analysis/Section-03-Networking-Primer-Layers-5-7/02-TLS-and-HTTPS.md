# HTTPS and TLS: architecture and handshake

[Class index](README.md)

HTTPS preserves HTTP semantics while protecting transport. TLS authentication typically relies on certificate validation (chain to trusted root, hostname, validity, policy) and possession of private key. Modern TLS protects records using authenticated encryption; integrity and confidentiality are not equivalent to application authorization. A padlock does not mean service is benign. IP/port/size/timing remain observable, and DNS/SNI visibility depends on encryption such as ECH and capture position.

## TLS version differences

| Detail | TLS 1.2 (typical full handshake) | TLS 1.3 |
|---|---|---|
| Key schedule | Premaster/master secret for applicable key exchange | HKDF extract/expand with early/handshake/master and traffic secrets |
| Handshake visibility | More messages commonly visible before cipher activation | ClientHello and ServerHello visible; later messages protected |
| Cipher suites | Can identify key exchange/auth + record cipher | Specify AEAD + hash; key exchange/auth separately |
| Compression | Legacy capability, generally disabled | Null legacy field only |
| Resumption | Session ID/ticket mechanisms | PSK/tickets; optional 0-RTT with replay caveat |

In TLS 1.3 a ClientHello offers versions, key share and ALPN; ServerHello chooses parameters; encrypted extensions, certificate and CertificateVerify (unless PSK-only), Finished validate identity and transcript; client Finished confirms transcript. Optional mutual TLS adds client certificate. HTTP application content is protected after negotiated handshake (0-RTT exceptions are encrypted early data, with caveats). A protected record's outer type can be 23 while inner type is handshake or alert. TCP ACKs are not TLS records. QUIC carries TLS handshake messages and encrypts QUIC frames without the same record framing.

## Optional local demonstration

Use standard Python 3 with TLS 1.3-enabled OpenSSL and the `openssl` CLI. The classroom fixture generates one-day self-signed certificate and disposable private key in an isolated temporary directory; client trusts only that certificate and checks hostname demo.example. No OS/browser trust store modification and no sockets. It exchanges a fictional HTTP request/response via MemoryBIO, saves real TLS bytes in an artificial Ethernet/TCP trace and deletes the temporary key. Look for ClientHello, ServerHello and protected records without supplying decryption keys. Endpoint text confirms the response, but observable ciphertext does not show HTTP method. Do not disable certificate validation to fix an error: verify local OpenSSL/Python support, system time and expected hostname.

References: [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446), [RFC 5246](https://www.rfc-editor.org/rfc/rfc5246), [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996), [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114), [Python ssl](https://docs.python.org/3/library/ssl.html), [OpenSSL req](https://docs.openssl.org/master/man1/openssl-req/).
