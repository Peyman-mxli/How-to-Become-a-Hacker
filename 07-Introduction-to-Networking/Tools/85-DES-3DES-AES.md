# DES 3DES AES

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
