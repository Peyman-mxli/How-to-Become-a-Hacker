# Block Cipher Modes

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
