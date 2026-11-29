# Elliptic curve key agreement and signatures

## ECDH and ECDSA
ECC (elliptic curve cryptography) uses group operations on curve points over finite fields. For a short Weierstrass curve, y² = x³ + ax + b mod p with nonsingular parameters; other representations exist (Montgomery curves for X25519). G base point; private scalar d; public point Q=dG. Scalar multiplication is repeated group addition conceptually, not ordinary multiplication of coordinates. Recovering scalar from point is elliptic-curve discrete logarithm problem. ECDH: Alice A=aG, Bob B=bG, shared point aB=bA=abG; protocol extracts shared secret and derives keys. Use validated parameters/inputs, e.g. X25519 (RFC 7748) or approved P-256, with vetted library and authentication. X25519 is key agreement, Ed25519 is signature scheme, ECDSA is distinct signature scheme. ECDH alone does not authenticate or guarantee forward secrecy; ephemeral ECDHE with proper authentication and erasure can provide it. Efficiency generally favorable compared with finite-field DH/RSA at similar strength, not absolute security ranking.
```mermaid
sequenceDiagram
 A->>B: A = aG
 B->>A: B = bG
 Note over A,B: aB = bA = abG
```
ECDSA (Elliptic Curve Digital Signature Algorithm) signs a message using private key and verifies with public key. Hash message; signing algorithm uses a per-signature nonce (secure random or deterministic method) and produces pair (r,s); verification checks signature and message with trusted public key. Nonce reuse/bias can expose private key; do not implement signing or nonce generation yourself. ECDSA is not encryption or key exchange. Signatures provide integrity and authenticity relative to a trusted key; not confidentiality or unconditional legal nonrepudiation. 
```mermaid
flowchart LR
 M[Message] --> H[Hash and sign with private key]
 H --> S[Signature]
 M --> V[Verify with trusted public key]
 S --> V
 V --> R[Valid or invalid]
```
| Algorithm | Main purpose | Classical security considerations |
|---|---|---|
| DH / DHE | Agreement | Strong group, validation, authentication; ephemeral DHE for forward secrecy |
| RSA | Encryption/transport and signatures | Adequate modulus, OAEP/PSS, no static TLS 1.3 transport |
| ECDH / ECDHE | Agreement | Approved group and authentication; ephemeral ECDHE for forward secrecy |
| ECDSA | Signatures | Trusted key, secure nonce, approved curve |
| AES | Symmetric encryption | AEAD mode, key and nonce lifecycle |
Illustrative comparable classical strength, NIST SP 800-57: AES-128 ~128 bits, RSA 3072-bit modulus, finite-field DH 3072-bit modulus with suitable subgroup, ECC 256-bit group size (approximate). Key lengths across algorithms not directly comparable. No classical public-key algorithm above is considered quantum-resistant; NIST FIPS 203 ML-KEM is a post-quantum key encapsulation mechanism (supplemental context, not in source). Use standards-based migration, not custom crypto.

## Practical reference and projects
Read-only local version checks on Windows PowerShell or Ubuntu WSL2 if installed: openssl version; ssh -V; python --version. Windows curl.exe --version or Linux curl --version displays TLS backend; no network traffic. Local isolated arithmetic examples above use standard library only. For optional offline digest demonstration: python -c "import hashlib; print(hashlib.sha256(b'hello').hexdigest())" expected 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824. Hash not signature or key exchange. Free vetted tools OpenSSL, OpenSSH, Python cryptography library, Wireshark. No installation required. Existing authorized capture filter tls.handshake, tls.handshake.type == 1 (ClientHello), tls.handshake.type == 2 (ServerHello), isakmp, esp, ssh; TShark -r example.pcapng -Y "tls.handshake" -n reads existing capture; -r file -Y display filter -n numeric. TLS 1.3 encrypts most handshake after ServerHello; capture alone does not reveal private keys or decrypted payload. 
TLS 1.3 example (supplemental): ClientHello supported versions/groups and key share; ServerHello chosen parameters/share; KDF derives handshake keys; server sends encrypted EncryptedExtensions, Certificate, CertificateVerify and Finished in certificate-authenticated handshake; client validates certificate/identity and signature, sends Finished; application traffic protected with AEAD. Optional client authentication and PSK modes exist. TLS 1.3 RFC 9846 supersedes RFC 8446; static RSA transport removed, signatures still supported; PSK-only and 0-RTT have forward-secrecy limitations, early data replay risks. 
```mermaid
sequenceDiagram
 C->>S: ClientHello + key share
 S-->>C: ServerHello + key share
 Note over C,S: Derive handshake keys
 S-->>C: Encrypted certificate, signature and Finished
 C->>S: Finished
 C->>S: AEAD application data
```
UniTrack: HTTPS certificate and authenticated key agreement protect transport; salted scrypt password hashing protects stored credentials, distinct from key exchange; MFA and role checks separate; session keys handled by vetted TLS library/proxy, not hand-coded DH/RSA. ProTrack-MX: HTTPS to Supabase, certificate verification and RLS distinct layers; no verified deployment change. HTB: VPN uses configured negotiation and authenticated keys; do not publish profiles. No real key generation, packet capture, installation, network operation or application changes.

## Official references
- [RFC 9846 TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846) (supersedes [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446))
- [RFC 7748 X25519/X448](https://www.rfc-editor.org/rfc/rfc7748)
- [RFC 5869 HKDF](https://www.rfc-editor.org/rfc/rfc5869)
- [RFC 8017 RSA PKCS #1](https://www.rfc-editor.org/rfc/rfc8017)
- [NIST SP 800-57 Part 1 Rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST FIPS 186-5 digital signatures](https://csrc.nist.gov/pubs/fips/186-5/final)
- [NIST FIPS 203 ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [RFC 4556 PKINIT](https://www.rfc-editor.org/rfc/rfc4556)
- [RFC 2409 historical IKEv1](https://www.rfc-editor.org/rfc/rfc2409)
- [RFC 9395 IKEv1 deprecation](https://www.rfc-editor.org/rfc/rfc9395)
- [RFC 7296 IKEv2](https://www.rfc-editor.org/rfc/rfc7296)
- [OpenSSL](https://www.openssl.org/), [OpenSSH](https://www.openssh.com/), [cryptography](https://cryptography.io/), [Wireshark](https://www.wireshark.org/)
