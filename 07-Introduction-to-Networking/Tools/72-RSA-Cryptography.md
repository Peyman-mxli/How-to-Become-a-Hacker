# RSA cryptography

## RSA — Rivest, Shamir, Adleman
RSA is public-key cryptography supporting encryption/key transport and signatures through different standardized schemes. Choose large primes p,q; n=pq; toy teaching uses phi=(p-1)(q-1), public e coprime to phi and private d modular inverse of e. Public (n,e), private d and associated factors. Factoring n enables key recovery, but RSA security is not proven equivalent to factoring in every setting. Textbook modular operations are not secure encryption/signature schemes. RSA-OAEP for suitable encryption/key transport, RSA-PSS for signatures; use vetted implementations and policy-approved keys. Do not use textbook RSA to encrypt data.
Toy example p=61 q=53, n=3233, phi=3120, e=17, d=2753; message integer 65 -> ciphertext 2790 -> 65. 
```python
p, q = 61, 53
n = p*q
phi = (p-1)*(q-1)
e = 17
d = pow(e, -1, phi)
m = 65
c = pow(m, e, n)
print(n, phi, d, c, pow(c, d, n))
```
Expected 3233 3120 2753 2790 65. Python 3.8+ modular inverse; toy values public, insecure. 
```mermaid
flowchart LR
 P[Plaintext key material] --> E[Recipient public key encryption]
 E --> C[Ciphertext]
 C --> D[Recipient private key decryption]
```
RSA use cases: encryption of small key material (hybrid envelope encryption for documents/personal data), digital signatures of documents and messages, historical SSL/TLS key transport, certificates and authentication, Kerberos PKINIT (RFC 4556 public-key initial authentication supports DH and public-key delivery methods). TLS 1.3 removed static RSA key transport; RSA can still authenticate via RSA-PSS signatures. SSL obsolete. Historical RSA key transport lacks forward secrecy if long-term decrypting key later compromised and ciphertext recorded. RSA signature does not mean encrypting message with private key; use appropriate signature encoding and verification. 

## Cryptographic foundations
A key is a parameter used in encryption, decryption, signing, verification or key establishment. Security should depend on secret key protection rather than secrecy of the algorithm. Symmetric encryption uses shared secret keys (AES, ChaCha20); asymmetric cryptography uses related public/private keys. Hybrid protocols combine efficient symmetric data protection with asymmetric key establishment and authentication. Key agreement: both parties contribute to shared material (DH/ECDH); key transport: one party transfers key material protected for recipient (historical RSA); digital signatures prove possession of signing key and integrity of signed data, given trusted public key (ECDSA/RSA-PSS); KDF derives protocol-specific keys (HKDF). A raw shared secret is not automatically an AES key. HKDF extract/expand uses HMAC, salt and context/info to derive keys; protocols bind transcript and derive separate directional keys. AEAD (authenticated encryption with associated data), e.g. AES-GCM or ChaCha20-Poly1305, provides confidentiality and integrity with correct nonce use. Hashing is not encryption. Certificates bind identities to public keys subject to trust chain, hostname, validity and policy validation; signatures do not establish real-world identity without trust. 
```mermaid
flowchart LR
 A[Authenticated key agreement] --> B[Shared secret material]
 B --> C[KDF and transcript context]
 C --> D[Directional traffic keys]
 D --> E[AEAD protected data]
```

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
