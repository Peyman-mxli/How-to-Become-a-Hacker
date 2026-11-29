# IKEv2, security associations and NAT traversal

## 5. IKEv2, authentication and NAT traversal
IKE = Internet Key Exchange, control-plane protocol that negotiates cryptographic algorithms, authenticates peers and establishes IKE and Child SAs. Diffie-Hellman establishes shared key material without directly sending shared secret; does not itself authenticate peer. Certificates, strong PSK or supported EAP mechanisms establish identities. Nonces and key derivation generate keys; secure algorithms and verified trust matter. IKEv1 deprecated RFC 9395, do not deploy it as modern default. IKEv2 RFC 7296 typically initial IKE_SA_INIT exchange negotiates algorithms, exchanges DH public values/nonces, detects NAT; IKE_AUTH authenticates peers and establishes initial Child SA. Later CREATE_CHILD_SA can create/rekey SAs; INFORMATIONAL exchanges support management/deletion. Simplified successful flow, optional exchanges/extensions omitted. Rekey and PFS depend on proposals and exchange behavior; not automatic guarantee for every Child SA.

```mermaid
sequenceDiagram
 participant C as Client
 participant G as Gateway
 C->>G: IKE_SA_INIT request
 G-->>C: IKE_SA_INIT response
 C->>G: IKE_AUTH request (protected)
 G-->>C: IKE_AUTH response (protected)
 Note over C,G: IKE SA and initial Child SA pair
 C->>G: Protected ESP traffic
 G-->>C: Protected ESP traffic
```

IKE is separate from ESP: UDP 500 initially, UDP 4500 often when NAT traversal is used. NAT-T encapsulates ESP in UDP to traverse address/port translating devices (RFC 3948); both IKE and UDP-encapsulated ESP may use 4500. Native ESP uses IP protocol 50, not port 50. Native AH is IP protocol 51, not port 51; not normally needed for ESP-based VPN. NAT changes addresses authenticated by AH, so AH typically incompatible. IKEv2 supports other encapsulations/extensions, but this lesson describes common UDP operation.

| Firewall rule | When needed |
|---|---|
| UDP 500 to approved gateway | Ordinary IKE setup |
| UDP 4500 to approved gateway | NAT-T / configured UDP encapsulation |
| IP protocol 50 | Native ESP when not UDP-encapsulated |
| IP protocol 51 | Only when actually using AH |
| TCP 1723 + IP 47 | Historical PPTP; do not open for modern IPsec |

Permit only required traffic to approved peers/endpoints and necessary return traffic, enforce least privilege on decrypted traffic. Do not expose unrelated admin interfaces or all internal subnets. Typical remote access can have dynamic client addresses, so exact source restriction depends on design. Stateful policies and NAT configuration vary. No actual firewall changes.

## 3. IPsec — Internet Protocol Security
IPsec is a Layer 3 security architecture, not one cipher or one combined mandatory AH+ESP header. RFC 4301 defines the architecture. Security policy database (SPD) determines whether matching traffic is protected, bypassed or discarded. Security association database (SAD) stores active security parameters. An IPsec security association (SA) is unidirectional, containing protocol, SPI, keys, algorithms, sequence/replay state and lifetimes. A bidirectional exchange uses distinct directional SAs; IKEv2 Child SA negotiation commonly creates a pair. SPI is a security parameter index, not a password. Sequence numbers enable anti-replay checks where enabled. Authentication, confidentiality, integrity and anti-replay are different services.

| Feature | AH (RFC 4302) | ESP (RFC 4303) |
|---|---|---|
| IP protocol | 51 | 50 |
| Confidentiality | None | Optional by selected transform; normally enabled in secure VPN |
| Integrity/authenticity | Yes | Supported; authenticated encryption common |
| Protected IP header | Immutable/predictable portions | Outer IP header not covered by ESP |
| Anti-replay | Supported | Supported |
| NAT compatibility | Generally incompatible with address rewriting | UDP encapsulation NAT-T supported |

ESP does not need to add an AH header. AH authenticates selected immutable/predictable IP fields and payload, not mutable fields like TTL; provides no encryption. ESP encrypts selected payload and trailer when encryption enabled and authenticates according to negotiated algorithms; AES-GCM provides authenticated encryption. ESP header includes SPI and sequence number; optional explicit IV, padding, next-header field and authentication tag/trailer depend on transform. Outer endpoints and traffic timing/size remain visible. IPsec supports ESP; AH optional in RFC 4301 implementations.


## Official references
- [RFC 4301 IPsec architecture](https://www.rfc-editor.org/rfc/rfc4301)
- [RFC 4302 AH](https://www.rfc-editor.org/rfc/rfc4302)
- [RFC 4303 ESP](https://www.rfc-editor.org/rfc/rfc4303)
- [RFC 7296 IKEv2](https://www.rfc-editor.org/rfc/rfc7296)
- [RFC 9395 IKEv1 deprecation](https://www.rfc-editor.org/rfc/rfc9395)
- [RFC 3948 UDP encapsulation of ESP](https://www.rfc-editor.org/rfc/rfc3948)
- [RFC 2637 PPTP](https://www.rfc-editor.org/rfc/rfc2637)
- [RFC 2759 MS-CHAPv2](https://www.rfc-editor.org/rfc/rfc2759)
- [OpenVPN community documentation](https://openvpn.net/community-docs/)
- [WireGuard protocol](https://www.wireguard.com/protocol/)
- [strongSwan documentation](https://docs.strongswan.org/)
