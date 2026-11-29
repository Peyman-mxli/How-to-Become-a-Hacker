# AEAD Key Management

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
