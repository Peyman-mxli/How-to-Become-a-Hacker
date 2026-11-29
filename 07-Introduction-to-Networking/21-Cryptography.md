# Section 21 — Cryptography

Independent expanded English notes from learner-supplied HTB Academy final section, [official module](https://academy.hackthebox.com/course/preview/introduction-to-networking). Standards-based corrections and original examples are supplemental. No mandatory question; +10 displayed, not confirmed earned.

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
## DES and Triple DES
DES (Data Encryption Standard) is a historical symmetric 64-bit block cipher with a 64-bit encoded key including 8 parity bits (one per byte), leaving 56 effective key bits. Parity is not a cryptographic checksum. DES is a 16-round Feistel cipher, not a one-time pad; initial/final permutations and round-key-dependent expansion, XOR, S-box substitution and permutation. Feistel round L_i=R_(i-1), R_i=L_(i-1) XOR F(R_(i-1),K_i); decryption reverses round-key order. 2^56 = 72,057,594,037,927,936 possible effective keys. Too small for modern protection. Block encryption alone does not hide repeated patterns across a message. 
```mermaid
flowchart LR
 P[64-bit plaintext] --> I[Initial permutation]
 I --> F[16 Feistel rounds]
 F --> O[Final permutation]
 O --> C[64-bit ciphertext]
```
3DES/TDEA repeats the DES primitive in encrypt-decrypt-encrypt (EDE) sequence with keys K1 K2 K3; C=E_K3(D_K2(E_K1(P))). Decrypt reverse order D_K1(E_K2(D_K3(C))). If all keys equal, EDE reduces to DES. Three independent keys supply nominal 168 key bits (excluding parity), commonly ~112-bit classical strength due to meet-in-the-middle attacks, not 168-bit security. Two-key TDEA reuses K1 as K3 and is obsolete. 64-bit block size limits safe data volume even with longer keys. NIST withdrew SP 800-67 Rev 2 on January 1 2024; TDEA disallowed for applying new cryptographic protection after 2023, legacy decryption/unwrapping/verification allowed under transition rules. Retire DES/3DES, migrate using reviewed protocols; no brute force or key recovery performed.
```mermaid
flowchart LR
 P[Plaintext block] --> E[DES encrypt K1]
 E --> D[DES decrypt K2]
 D --> F[DES encrypt K3]
 F --> C[Ciphertext block]
```
## AES — Advanced Encryption Standard
AES is the standardized subset of Rijndael (FIPS 197), a symmetric substitution-permutation network with fixed 128-bit (16-byte) blocks, keys 128/192/256 bits (16/24/32 bytes), and 10/12/14 rounds respectively. Key size is not block size. State represented as 4x4 bytes (column-major); key expansion derives round keys. Initial AddRoundKey XOR; intermediate rounds SubBytes (nonlinear S-box), ShiftRows (cyclic row shifts), MixColumns (linear finite-field mixing), AddRoundKey; final round omits MixColumns. Inverse transformations recover plaintext with appropriate key. AES does not inherently authenticate data; mode and protocol matter. Parallelization depends on mode (CBC encryption sequential, CTR/GCM parallelizable); hardware AES instructions and implementations affect speed. No universal fastest/most secure algorithm claim. AES-128 and AES-256 both strong when properly used. Key-space comparison: DES 2^56, AES-128 2^128, AES-192 2^192, AES-256 2^256; not identical to measured security or time to break. 
| Variant | Key bytes | Block bytes | Rounds |
|---|---:|---:|---:|
| AES-128 | 16 | 16 | 10 |
| AES-192 | 24 | 16 | 12 |
| AES-256 | 32 | 16 | 14 |
```mermaid
flowchart TD
 P[128-bit block] --> A[Initial AddRoundKey]
 A --> S[SubBytes]
 S --> R[ShiftRows]
 R --> M[MixColumns]
 M --> K[AddRoundKey]
 K --> Q[Repeat intermediate rounds]
 Q --> F[Final SubBytes ShiftRows AddRoundKey]
 F --> C[128-bit ciphertext]
```
AES use: IEEE 802.11i/WPA2 CCMP (AES-CCM), WPA3 configurations, IPsec ESP (e.g. AES-GCM), SSH suites, VoIP/SRTP profiles, OpenPGP, OpenSSL TLS and local storage. Not every deployment uses AES; ChaCha20-Poly1305 is an alternative AEAD. BitLocker modern default commonly XTS-AES-128; CBC supported depending policy/volume, not generic CFB/CTR. XTS protects storage confidentiality, not complete integrity. VeraCrypt uses XTS for supported block ciphers, not universal CBC. TLS 1.3 uses AEAD, not CBC; historical TLS versions had CBC suites. AES has no universal default mode.
## Block cipher modes — all six supplied entries
P_i plaintext block, C_i ciphertext block, E_K block encryption, D_K inverse, XOR bitwise exclusive OR. NIST SP 800-38A specifies five confidentiality modes; SP 800-38D specifies GCM authenticated encryption. IV/nonce requirements differ per mode; these are conceptual formulas, not a custom implementation.
### ECB — Electronic Codebook
C_i=E_K(P_i). Independent blocks, same key and equal plaintext blocks produce equal ciphertext blocks. No IV, block-aligned input (padding when needed), no integrity. Avoid for general message/file encryption. Original pattern model A B A C -> X Y X Z: repeated positions remain apparent. Letters symbolic, not actual ciphertext.
```mermaid
flowchart TD
 P1[Block A] --> E1[Encrypt K] --> C1[Block X]
 P2[Block B] --> E2[Encrypt K] --> C2[Block Y]
 P3[Block A] --> E3[Encrypt K] --> C3[Block X]
```
### CBC — Cipher Block Chaining
C_0=IV; C_i=E_K(P_i XOR C_(i-1)); P_i=D_K(C_i) XOR C_(i-1). Use unpredictable IV and authenticated IV/ciphertext, block padding when needed. Sequential encryption, parallelizable decryption. Confidentiality only; malleability and padding-oracle risks when improperly authenticated/handled. Prefer AEAD for new applications; legacy protocol compatibility only with correct authenticated construction.
```mermaid
flowchart LR
 IV[IV] --> X1[XOR with P1] --> E1[Encrypt K] --> C1[C1]
 C1 --> X2[XOR with P2] --> E2[Encrypt K] --> C2[C2]
```
### CFB — Cipher Feedback
Full-block example C_i=P_i XOR E_K(C_(i-1)), C_0=IV; smaller feedback segment variants exist. Encrypt previous ciphertext to obtain keystream; ciphertext fed back. Unpredictable IV, no block padding requirement for supported segment lengths, no authentication. Uses block encryption primitive in both directions. Legacy streaming use; not automatically modern BitLocker mode.
```mermaid
flowchart LR
 IV[IV] --> E[Encrypt K] --> X[XOR plaintext] --> C[Ciphertext]
 C --> N[Next feedback input]
```
### OFB — Output Feedback
O_0=IV; O_i=E_K(O_(i-1)); C_i=P_i XOR O_i. Feed previous cipher output rather than ciphertext. Unique IV under each key, no full-block padding, keystream reuse catastrophic; confidentiality only. Not necessarily superior to CFB; use protocol-approved AEAD for modern traffic.
```mermaid
flowchart LR
 IV[IV] --> E1[Encrypt K] --> O1[Output 1]
 O1 --> X1[XOR plaintext] --> C1[Ciphertext 1]
 O1 --> E2[Encrypt K] --> O2[Output 2]
```
### CTR — Counter
C_i=P_i XOR E_K(T_i), with unique counter blocks T_i for each key across messages. Encrypt counters, XOR keystream with plaintext/ciphertext. Parallelizable, random access, no full-block padding, never reuse counter block/nonce with same key, prevent wraparound. Does not authenticate data. Used as component in GCM and other approved constructions.
```mermaid
flowchart LR
 T1[Nonce plus counter 1] --> E1[Encrypt K] --> X1[XOR P1] --> C1[C1]
 T2[Nonce plus counter 2] --> E2[Encrypt K] --> X2[XOR P2] --> C2[C2]
```
### GCM — Galois/Counter Mode
AEAD (authenticated encryption with associated data): AES-CTR-like confidentiality plus GHASH-based authentication of ciphertext, AAD and lengths with key-dependent tag generation. Inputs key, unique nonce (96 bits convention), plaintext, optional AAD. Outputs ciphertext and tag (commonly 128 bits); nonce and AAD need not be secret. AAD is authenticated but not encrypted. Verify tag before releasing plaintext; fail closed. Nonce reuse under same key can destroy confidentiality and integrity; select nonce management appropriate to protocol and per-key usage limits; don't generate unlimited random nonces without limits. AES-GCM is widely used in TLS 1.3, IPsec and applications; no mode alone guarantees security.
```mermaid
flowchart TD
 N[Unique nonce and key] --> E[AES counter encryption]
 P[Plaintext] --> E
 E --> C[Ciphertext]
 C --> H[GHASH and tag generation]
 A[AAD] --> H
 N --> H
 H --> T[Authentication tag]
 C --> V[Authenticated decryption]
 T --> V
 A --> V
 N --> V
 V --> R[Plaintext or reject]
```
| Mode | IV/nonce rule | Padding | Integrity built in | Modern use |
|---|---|---|---|---|
| ECB | None | Block alignment | No | Avoid general messages |
| CBC | Unpredictable IV | Usually | No | Legacy authenticated protocols |
| CFB | Unpredictable IV | No full-block padding | No | Legacy |
| OFB | Unique IV | No | No | Legacy |
| CTR | Unique counter blocks per key | No | No | Component of authenticated schemes |
| GCM | Unique nonce per key | No | Yes | Modern AEAD |
Padding example PKCS#7: for AES 16-byte block and 13 bytes input, append 03 03 03; exactly 16 bytes input requires full block of sixteen 10 hex bytes. Do not write custom padding validation. XTS for disk sector confidentiality; not AEAD. 
## Practical examples and secure development
Read-only reference: openssl version; openssl list -cipher-algorithms (list does not prove allowed policy); python --version; Windows Get-BitLockerVolume (if available, administrator rights may be needed; do not expose recovery keys). Linux python3 --version. No installation or commands on user's system. Python AES-GCM using established cryptography library (only if already available):
```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
import os

key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)
aad = b"lesson-21"
plaintext = b"Networking lesson"
sealed = aes.encrypt(nonce, plaintext, aad)
assert aes.decrypt(nonce, sealed, aad) == plaintext
print("Round trip verified")
tampered = bytes([sealed[0] ^ 1]) + sealed[1:]
try:
    aes.decrypt(nonce, tampered, aad)
except InvalidTag:
    print("Modified ciphertext rejected")
```
Expected: Round trip verified / Modified ciphertext rejected. AESGCM.encrypt returns ciphertext with appended 16-byte tag. Fresh generated key for this one-message example; os.urandom(12) gives 96-bit nonce. Never reuse nonce for encryption under same key. Changing a local toy ciphertext demonstrates integrity, no network traffic. No fixed actual keys or secrets. Not a production key store or file format. Standard-library example: print(2**56), print(2**128) gives key-space counts, not crack time. Offline HTML companion uses symbolic ECB pattern view, key-size/round reference and actual browser Web Crypto AES-GCM with fresh key per run, 12-byte nonce and optional authenticated context; only synthetic lesson input; tag verification and tamper rejection. No external requests, no persistent storage. Browser secure-context availability varies; check error handling. 
Wireshark filters tls, tls.handshake, esp, ssh; negotiation metadata can indicate suites where visible, not prove all configuration or reveal keys. TShark offline: tshark -r example.pcapng -Y "tls.handshake" -n. No capture supplied. Free OpenSSL, Python cryptography, Web Crypto, GnuPG, Wireshark; use approved maintained libraries. 
UniTrack: HTTPS protects student data in transit; existing scrypt password verifier and TOTP distinct from AES; consider authenticated encryption for selected sensitive records with proper key custody, rotation and backups. QR identifiers are not secret keys; enforce server authorization and audit. ProTrack-MX: HTTPS/TLS protects API traffic, database access policies/RLS enforce authorization; encryption at rest and TLS settings require verification, no assumed implementation. Do not publish API keys, passwords, tokens or real records. No application changes.

## Visual resources
![Cryptography visual atlas](Assets/21-Cryptography-Visual-Atlas.svg)
[Ten original framed panels](Assets/21-Cryptography-Visual-Atlas.svg). [Offline interactive companion](Assets/21-Cryptography-Interactive.html) — key sizes, symbolic ECB pattern and Web Crypto AES-GCM demonstration. Download and open locally; browser support varies. Original recreations, not pixel-identical exports.
## Individual technical guides
- [Symmetric Public Key Cryptography](Tools/84-Symmetric-Public-Key-Cryptography.md)
- [DES 3DES AES](Tools/85-DES-3DES-AES.md)
- [Block Cipher Modes](Tools/86-Block-Cipher-Modes.md)
- [AEAD Key Management](Tools/87-AEAD-Key-Management.md)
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

## Final checkpoint
All 21 supplied sections documented; platform completion and final reward await learner confirmation. No mandatory questions in this section, no live tests or installations. Next: click Mark Complete, confirm HTB module completion, then choose next module and open a new chat with handoff.
