# IKEv1 historical modes, IKEv2 and PSK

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
