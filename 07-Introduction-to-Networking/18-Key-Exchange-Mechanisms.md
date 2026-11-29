# Section 18 — Key Exchange Mechanisms

Source: learner-supplied [HTB Academy Introduction to Networking](https://academy.hackthebox.com/course/preview/introduction-to-networking), Section 18. Independent English explanation, original arithmetic examples, standards-based corrections and supplemental concepts. No mandatory questions; +10 displayed, not confirmed earned.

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

## Internet Key Exchange (IKE)
IKE negotiates IPsec algorithms, key material and security associations and authenticates peers; AES encrypts data, not IKE key agreement itself. RSA signatures may authenticate IKE peers; DH/ECDH commonly establish key material. IKEv1 Main Mode and Aggressive Mode are historical Phase 1 exchanges, not three vs two protocol phases. Main Mode typically six messages (three round trips): proposal negotiation, DH/nonces, protected identities/authentication. Aggressive Mode typically three messages: combines exchanges, lacks ordinary identity protection; historical PSK configurations expose authentication material to offline guessing risk. No credential recovery examples. Phase 2 Quick Mode negotiates IPsec SAs separately. RFC 9395 deprecates IKEv1; prefer IKEv2, which does not use these modes. 
```mermaid
sequenceDiagram
 participant A as Initiator
 participant B as Responder
 A->>B: Proposal
 B-->>A: Selection
 A->>B: Key agreement material
 B-->>A: Key agreement material
 A->>B: Protected authentication
 B-->>A: Protected authentication
 Note over A,B: Historical IKEv1 Main Mode
```
```mermaid
sequenceDiagram
 A->>B: Combined initial exchange
 B-->>A: Combined response
 A->>B: Authentication confirmation
 Note over A,B: Historical IKEv1 Aggressive Mode
```
| Feature | IKEv1 Main | IKEv1 Aggressive | IKEv2 |
|---|---|---|---|
| Typical initial messages | 6 | 3 | 4 (two exchanges) |
| Identity protection | Normally protected after key agreement | Limited/absent ordinary protection | Protected IKE_AUTH identities against passive observer; active-peer caveats |
| Status | Deprecated | Deprecated | Preferred with approved algorithms |
IKEv2 IKE_SA_INIT negotiates parameters and exchanges DH public values and nonces; IKE_AUTH authenticates and typically establishes initial Child SA; CREATE_CHILD_SA rekeys/creates; INFORMATIONAL handles control. Optional exchanges omitted. UDP 500/4500, ESP IP 50 or UDP encapsulated. PSK is a secret provisioned out-of-band before authentication; it authenticates peers within protocol, is not ordinarily transmitted and is not directly the data encryption key. Use high-entropy independent random PSK, secure provisioning and storage, rotation/revocation, per-peer keys where feasible; avoid shared human passwords. Certificates scale identity and revocation, but require PKI operations. MITM cannot simply recover a strong PSK from properly authenticated exchange; compromise, weak guessing and implementation mistakes are risks. PSK alone doesn't guarantee forward secrecy; DH contribution and erasure matter. Never publish keys, profiles or private configs.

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

## Visual resources
![Key exchange visual atlas](Assets/18-Key-Exchange-Mechanisms-Visual-Atlas.svg)
[Atlas](Assets/18-Key-Exchange-Mechanisms-Visual-Atlas.svg) — ten original panels. [Offline companion](Assets/18-Key-Exchange-Mechanisms-Interactive.html) — DH calculator, textbook RSA arithmetic, IKE mode comparison, signature concept (four views). Download and open locally; no network operations. Toy arithmetic only; original recreations, not pixel-identical exports.
## Individual guides
- [71 DH and authenticated agreement](Tools/71-Diffie-Hellman-Key-Agreement.md)
- [72 RSA encryption and signatures](Tools/72-RSA-Cryptography.md)
- [73 ECDH and ECDSA](Tools/73-ECDH-ECDSA.md)
- [74 IKE modes and PSK](Tools/74-IKE-Modes-PSK.md)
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

## Checkpoint
No mandatory question or required exercise. Await Mark Complete & Next and Section 19. Platform completion not independently confirmed.
