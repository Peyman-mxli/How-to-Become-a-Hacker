# Diffie-Hellman and authenticated key agreement

## Cryptographic foundations
A key is a parameter used in encryption, decryption, signing, verification or key establishment. Security should depend on secret key protection rather than secrecy of the algorithm. Symmetric encryption uses shared secret keys (AES, ChaCha20); asymmetric cryptography uses related public/private keys. Hybrid protocols combine efficient symmetric data protection with asymmetric key establishment and authentication. Key agreement: both parties contribute to shared material (DH/ECDH); key transport: one party transfers key material protected for recipient (historical RSA); digital signatures prove possession of signing key and integrity of signed data, given trusted public key (ECDSA/RSA-PSS); KDF derives protocol-specific keys (HKDF). A raw shared secret is not automatically an AES key. HKDF extract/expand uses HMAC, salt and context/info to derive keys; protocols bind transcript and derive separate directional keys. AEAD (authenticated encryption with associated data), e.g. AES-GCM or ChaCha20-Poly1305, provides confidentiality and integrity with correct nonce use. Hashing is not encryption. Certificates bind identities to public keys subject to trust chain, hostname, validity and policy validation; signatures do not establish real-world identity without trust. 
```mermaid
flowchart LR
 A[Authenticated key agreement] --> B[Shared secret material]
 B --> C[KDF and transcript context]
 C --> D[Directional traffic keys]
 D --> E[AEAD protected data]
```

## Diffie-Hellman (DH)
Finite-field DH uses public group parameters p (prime modulus) and g (generator of an appropriate group/subgroup). Alice chooses private exponent a and Bob b; A=g^a mod p and B=g^b mod p are public. Alice computes B^a mod p, Bob A^b mod p, both equal g^(ab) mod p. Security relies on suitable group and computational DH assumptions related to discrete logarithms, fresh unpredictable secrets, public-key validation and authentication. Raw DH is not encryption. No prior shared secret needed for agreement, but authenticated trust is required for secure communication. 
Original toy example: p=23, g=5, a=6, b=15; A=8, B=19; 19^6 mod 23=2 and 8^15 mod 23=2. Tiny numbers intentionally insecure; not production implementation. 
```mermaid
sequenceDiagram
 participant A as Alice
 participant B as Bob
 Note over A,B: Public p=23 g=5
 A->>B: Public A=8
 B->>A: Public B=19
 Note over A: Private a=6; shared 2
 Note over B: Private b=15; shared 2
```
```python
p, g = 23, 5
a, b = 6, 15
A, B = pow(g, a, p), pow(g, b, p)
s_a, s_b = pow(B, a, p), pow(A, b, p)
print(A, B)
print(s_a, s_b)
assert s_a == s_b
```
Expected 8 19, then 2 2. pow(base, exponent, modulus) performs modular exponentiation efficiently. Offline arithmetic only.
### MITM and authenticated agreement
Unauthenticated DH is susceptible to active man-in-the-middle (MITM) interference: an intermediary may substitute public key shares, producing separate trust relationships; matching secrets within each relationship do not prove the intended peer. A passive observer does not learn the secret simply from public shares under appropriate assumptions. Defense: authenticated handshake/transcript, validated certificate or pinned key under approved policy, trusted PSK with proper protocol, fresh randomness, secure groups; never bypass verification. Conceptual threat model, no interception procedure or live attack.
```mermaid
flowchart LR
 A[Alice] --- M[Untrusted intermediary]
 M --- B[Bob]
 A -. Intended authenticated relationship .- B
```
Finite-field DH generally has larger parameters than ECC at comparable classical security strength; actual performance depends on implementation/hardware/group. DHE uses ephemeral DH keys; ECDHE uses ephemeral ECDH. Forward secrecy limits past-session exposure after later compromise of long-term authentication keys, assuming ephemeral secrets and traffic keys erased and protocol correctly configured. It does not protect data from endpoint compromise during session, logged secrets or every PSK/early-data mode.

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
