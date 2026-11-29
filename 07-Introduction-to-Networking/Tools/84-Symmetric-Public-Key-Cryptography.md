# Symmetric Public Key Cryptography

## Foundations and hybrid cryptography
Confidentiality prevents unauthorized reading; integrity detects modification; authentication verifies identity or origin; signatures can support accountability/non-repudiation subject to trusted keys and policy. Encryption alone does not guarantee integrity. Plaintext, ciphertext, cipher, key, IV (initialization vector), nonce, authentication tag and cryptanalysis are distinct terms. Hashing is not encryption; SHA-256 gives a digest, scrypt derives a password verifier/key, Base64 and hex are reversible representations. Symmetric algorithms use a shared secret for encryption/decryption; asymmetric encryption uses recipient public key to encrypt and associated private key to decrypt (e.g. RSA-OAEP). Signatures instead use private signing key and trusted public verification key, not "private-key encryption". ECC is a family including ECDH agreement and ECDSA signatures, not a single encryption algorithm. OpenPGP is a hybrid message format/protocol (RFC 9580), not an individual cipher. Public keys need authenticated distribution, certificates or verified fingerprints; public-key methods do not remove trust/key-management problems. Hybrid systems establish or transport key material then derive symmetric data keys. TLS, SSH, VPNs, PKI, digital signatures and cloud services use these roles in differing ways. Modern algorithms with appropriate parameters are computationally difficult to attack, not impossible; endpoints, implementation, key theft, nonce misuse and quantum threats matter. 
```mermaid
flowchart LR
 P[Plaintext] --> E[Encrypt with key]
 E --> C[Ciphertext]
 C --> D[Decrypt with appropriate key]
 D --> R[Plaintext]
```
```mermaid
flowchart LR
 A[Authenticated public key agreement or transport] --> K[Derived symmetric session key]
 K --> E[Authenticated encryption of bulk data]
 E --> R[Recipient verifies tag then receives plaintext]
```
| Property | Symmetric | Public-key |
|---|---|---|
| Keys | Shared secret | Related public/private pair |
| Typical use | Bulk encryption | Agreement, key transport or signatures depending on algorithm |
| Examples | AES, ChaCha20 | RSA, ECDH, ECDSA |
| Key distribution | Secure provisioning/establishment needed | Public key must be authenticated; private key protected |
| Performance | Usually efficient for bulk data | Typically costlier |
Lost key can prevent recovery; disclosed key may expose protected data. Use secure random generation, restricted key stores, rotation and recovery policy, separation of purposes, never commit keys or real data. Public-key cryptography emerged in the 1970s; modern secure channels overwhelmingly use hybrid rather than asymmetric encryption for every byte.
## Official references
- [FIPS 197 AES](https://csrc.nist.gov/pubs/fips/197/final)
- [SP 800-38A modes](https://csrc.nist.gov/pubs/sp/800/38/a/final)
- [SP 800-38D GCM](https://csrc.nist.gov/pubs/sp/800/38/d/final)
- [NIST TDEA withdrawal](https://csrc.nist.gov/News/2023/nist-to-withdraw-sp-800-67-rev-2)
- [NIST key management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [RFC 9580 OpenPGP](https://www.rfc-editor.org/rfc/rfc9580)
- [BitLocker overview](https://learn.microsoft.com/windows/security/operating-system-security/data-protection/bitlocker/)
- [Python AESGCM](https://cryptography.io/en/latest/hazmat/primitives/aead/)
- [Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API)
- [OpenSSL](https://www.openssl.org/), [GnuPG](https://gnupg.org/), [Wireshark](https://www.wireshark.org/)
