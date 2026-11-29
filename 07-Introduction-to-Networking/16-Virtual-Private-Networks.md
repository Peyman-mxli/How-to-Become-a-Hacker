# Section 16 — Virtual Private Networks

Source: learner-supplied HTB Academy Section 16, [official course](https://academy.hackthebox.com/course/preview/introduction-to-networking). Original expanded study notes, with standards-based corrections and supplemental examples identified. No mandatory questions, +10 displayed, not confirmed earned.

## 1. VPN fundamentals and architecture

VPN means Virtual Private Network: private logical connectivity over another network. A secure VPN uses authenticated encryption or other appropriate cryptographic protections; not all technologies marketed as VPNs encrypt. The supplied HTB lesson emphasizes remote access by an administrator and site-to-site links between branches. A VPN can reduce the need to expose private services publicly and use existing Internet infrastructure instead of dedicated circuits. Costs still include infrastructure, management, monitoring and capacity.

Remote access: an authorized client authenticates a gateway, establishes a tunnel and may receive a virtual internal IP address and routes. Example (fictional): client physical address 192.168.1.20, assigned VPN address 10.8.0.10, approved internal service 10.20.30.40. Public tunnel endpoint 198.51.100.10 (documentation only). A virtual interface may be visible (e.g. tun0, wg0), or an IPsec implementation may use policy-based forwarding without a conventional tunnel interface. Authentication is not authorization to all internal resources; enforce least privilege, MFA where supported, device identity, ACLs/firewalls, application authorization and audit logs.

```mermaid
flowchart LR
 C[Remote client] ==>|Encrypted tunnel across Internet| G[VPN gateway]
 G --> F[Firewall / access policy]
 F --> S[Approved internal services]
```

Site-to-site: gateways connect authorized subnets, e.g. headquarters 10.10.0.0/16 and branch 10.20.0.0/16. Hosts may not need individual VPN clients. Routes, peer authentication, nonoverlapping prefixes and security policy must agree. VPN does not imply one shared Layer 2 broadcast domain.

```mermaid
flowchart LR
 A[Headquarters 10.10.0.0/16] --> G1[Gateway A]
 G1 ==>|Encrypted tunnel| G2[Gateway B]
 G2 --> B[Branch 10.20.0.0/16]
```

| Component | Responsibility |
|---|---|
| VPN client | Establish and maintain authorized tunnel |
| VPN server/gateway | Authenticate peers, terminate tunnel, route permitted traffic |
| Encryption | Confidentiality using suitable ciphers, e.g. AES-GCM |
| Authentication | Certificates, keys, strong PSKs or supported identity mechanisms |
| Integrity and replay defense | Detect unauthorized changes/replayed packets |
| Routing and DNS | Determine traffic entering tunnel and private name resolution |
| Firewall/authorization | Restrict users, destinations and services |

Full tunnel normally routes default traffic through VPN gateway; split tunnel routes specified prefixes through VPN, other traffic via ordinary path. Example split tunnel: destination 10.20.30.40 uses 10.20.0.0/16 tunnel route; 203.0.113.20 uses ordinary default gateway. Full tunnel must account for IPv4 and IPv6 and preserve reachability of the VPN endpoint itself. DNS behavior depends on client configuration; split DNS can resolve private zones through organizational resolvers. VPNs do not automatically encrypt beyond their endpoints, guarantee anonymity, prevent malware or prevent all DNS/IPv6 leaks. Tunnel overhead can reduce effective MTU; path MTU discovery, approved configuration and ICMP error handling matter. Avoid changing routes or disabling firewalls casually.

```mermaid
flowchart TD
 H[Client traffic] --> D{Destination matches VPN policy?}
 D -->|Yes| T[VPN gateway]
 D -->|No in split tunnel| I[Ordinary Internet path]
```

## 2. VPN protocol comparison

| Technology | Conventional transport | Security and purpose |
|---|---|---|
| IPsec/IKEv2 | UDP 500/4500; ESP IP 50 | Network-layer authenticated VPN |
| AH | IP 51 | Integrity/authentication, no confidentiality |
| OpenVPN | UDP or TCP 1194 commonly, configurable | TLS-based key/control channel, protected data channel |
| WireGuard | UDP, often 51820, configurable | Modern encrypted Layer 3 tunnel using public-key peers |
| L2TP/IPsec | L2TP UDP 1701 inside IPsec; external IPsec identifiers | L2TP alone is not encryption |
| PPTP | TCP 1723 control, enhanced GRE IP 47 data | Historical, insecure, retire |
| IKEv1 | UDP 500/4500 | Deprecated by RFC 9395; prefer IKEv2 |

Not all VPNs use ESP or IKE. AES is a cipher, IPsec a protocol suite; neither is a VPN port. Port numbers are conventional and configurable where protocol permits. Protocol numbers 47,50,51 identify IP payloads, not TCP/UDP ports.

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

## 4. Transport and tunnel modes
Original packet [IP header][TCP/UDP header][application data]. In ESP transport mode original IP header remains visible and upper-layer payload is protected; typically host-to-host. In ESP tunnel mode new outer IP header routes encapsulated original IP packet, inner header and payload protected; common gateway-to-gateway or remote access. AH can operate in either mode but neither encrypts. Mode and cryptographic services are separate choices.

```text
Original:       [Original IP][TCP/UDP][Data]
ESP transport:  [Original IP][ESP header][Encrypted TCP/UDP + data + ESP trailer][Tag]
ESP tunnel:     [Outer IP][ESP header][Encrypted inner IP + TCP/UDP + data + ESP trailer][Tag]
AH transport:   [Original IP][AH][TCP/UDP][Data] (no encryption)
```
Layouts simplified; algorithm-dependent fields omitted. Example inner packet 10.10.1.20 -> 10.20.1.30, outer tunnel 192.0.2.10 -> 198.51.100.20, documentation addresses. Gateway decapsulates, validates and applies policy before forwarding. Ordinary router sees outer IP endpoints, not encrypted inner addresses. No universal fixed ESP overhead: outer IP version, transform, padding and NAT-T change size. Example hypothetical overhead 60 B with path MTU 1500 gives inner budget 1440 B, illustrative not actual measurement.

```mermaid
flowchart LR
 A[Inner IP packet] --> E[ESP encapsulation and protection]
 E --> O[Outer IP routes tunnel]
 O --> V[Peer verifies and decapsulates]
 V --> B[Authorized inner network]
```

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

## 6. PPTP — historical VPN
Point-to-Point Tunneling Protocol extends PPP (Point-to-Point Protocol). It encapsulates PPP frames using enhanced GRE over IP and a TCP 1723 control channel (RFC 2637). Historically PPP could carry IP, IPX and NetBEUI via appropriate negotiation. PPTP is encapsulation, not automatically secure encryption. Historically deployed with MS-CHAPv2 password authentication and MPPE (Microsoft Point-to-Point Encryption, RC4-based). MS-CHAPv2 uses DES-based challenge-response and has fundamental weaknesses; increasing password strength is not a reliable remedy for protocol design. The 2012 public demonstrations highlighted practical weaknesses, not a universal measured decline date. PPTP should be retired; choose approved IKEv2/IPsec, OpenVPN or WireGuard. L2TP alone does not encrypt; L2TP/IPsec is distinct. Do not publish credentials or attempt password recovery against real networks.

```mermaid
flowchart LR
 A[PPTP client] -->|TCP 1723 control| B[PPTP server]
 A -->|Enhanced GRE IP 47 carries PPP| B
```

## 7. Local diagnostics, safe examples and troubleshooting
Windows PowerShell read-only references:
```powershell
Get-NetAdapter
Get-NetIPConfiguration
Get-NetRoute -AddressFamily IPv4
Get-NetRoute -AddressFamily IPv6
Get-VpnConnection
```
Get-VpnConnection displays Windows-managed VPN profiles; third-party clients such as OpenVPN may not appear. Do not publish public endpoints, usernames or profile contents. Linux/WSL2:
```bash
ip -br address
ip route
ip -6 route
ip route get 10.20.30.40
```
-br compact output; route get calculates local route selection without sending test traffic to destination; example fictional destination only. Illustrative output: 10.20.30.40 dev tun0 src 10.8.0.10. dev identifies outgoing interface, src preferred source address. Actual WSL2 interfaces and routes may differ from Windows. No commands executed. On an approved local IPsec Linux host, ip xfrm policy shows kernel policy; avoid publishing ip xfrm state because it can contain sensitive key material. OpenVPN --version, wg --version and swanctl --version are optional local version checks if installed. Official free/open-source tools: [OpenVPN Community](https://openvpn.net/community/), [WireGuard](https://www.wireguard.com/install/), [strongSwan](https://docs.strongswan.org/), [Wireshark](https://www.wireshark.org/download.html), [iproute2](https://wiki.linuxfoundation.org/networking/iproute2). No installation needed. For HTB use the official authorized Academy VPN configuration and only assigned lab targets; no VPN profile secrets in GitHub.

Offline Wireshark filters: isakmp (IKE), esp, ah, udp.port == 500, udp.port == 4500, tcp.port == 1723, gre. TShark reads authorized existing captures: tshark -r example.pcapng -Y "isakmp || esp" -n. -r reads file, -Y display filter, -n disables name resolution. File placeholder, no actual capture. Encrypted payload not readable without authorized keys; do not share keys/captures. Wireshark may dissect UDP-encapsulated ESP depending on capture.

Troubleshooting sequence: verify approved gateway configuration and clock; verify client/gateway logs and authentication trust; confirm route and nonoverlapping prefixes; verify permitted ports/protocols/NAT; check DNS resolution and MTU; check application access separately. A successful VPN does not prove DNS, routing, authorization or service availability. Never disable certificate validation, MFA or firewalls just to make tunnel work.

Python standard library, offline split-tunnel model:
```python
import ipaddress
private = ipaddress.ip_network("10.20.0.0/16")
for value in ("10.20.30.40", "203.0.113.20"):
    addr = ipaddress.ip_address(value)
    print(value, "VPN" if addr in private else "ordinary route")
```
Expected:
```text
10.20.30.40 VPN
203.0.113.20 ordinary route
```
This is mathematical membership, not actual OS routing. Longest prefix, policy, metrics and address family matter in real systems.

## 8. Project applications and defensive design
UniTrack: authorized administrators connect to VPN gateway using MFA/device credentials, restricted management subnet, then HTTPS administrative interface; QR scanners and student clients do not gain admin access by being connected. Database remains private and reachable only by approved services. ProTrack-MX: cloud access via HTTPS and Supabase RLS; VPN may restrict approved administrative infrastructure where supported, not replace application authorization. No changes to either application. HTB: authorized lab VPN provides assigned routes and isolated lab access, not authorization to unrelated networks. Pwnbox is hosted remote workstation, not a VPN protocol. Protect downloaded profile; no credentials/flags published.

```mermaid
flowchart TD
 A[Authorized administrator] ==>|VPN + MFA where supported| G[Gateway]
 G --> F[Management access policy]
 F --> U[HTTPS UniTrack admin]
 U --> D[Private database]
 G --> L[Audit and monitoring]
```

## 9. Corrections to source
VPN does not inherently guarantee encryption; secure VPN choices do. Not every VPN uses ESP. AH does not encrypt, ESP does not require AH, and outer IP header remains visible in ESP tunnel mode. AH/ESP are IP protocol identifiers, not ports. IKEv1 is deprecated. Diffie-Hellman is key agreement, not peer authentication by itself. Firewall only allows protocols actually deployed; AH not necessary for ordinary ESP VPN. PPTP uses enhanced GRE plus TCP control, and should not be deployed. Source's 2012 date refers to known weaknesses, not proof of measured adoption trend. VPN does not remove need for application authorization or end-to-end TLS.

## Visual and interactive resources
![VPN visual atlas](Assets/16-Virtual-Private-Networks-Visual-Atlas.svg)
[Eight original illustrations](Assets/16-Virtual-Private-Networks-Visual-Atlas.svg). [Offline companion](Assets/16-Virtual-Private-Networks-Interactive.html): split/full tunnel routing model, ESP mode comparison, IKEv2 lifecycle (three views). Download HTML and open locally. No network requests; fictional addresses. Original recreations rather than exact chat UI exports.
## Individual guides
- [63 — IPsec AH, ESP and modes](Tools/63-IPsec-AH-ESP-Modes.md)
- [64 — IKEv2, security associations and NAT-T](Tools/64-IKEv2-NAT-Traversal.md)
- [65 — PPTP and VPN selection](Tools/65-PPTP-VPN-Selection.md)
- Existing [VPN architecture](Tools/08-VPN-Architecture.md), [OpenVPN](Tools/09-OpenVPN.md), [IPsec](Tools/38-IPsec.md).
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

## Checkpoint
Section 16 covered. No installation, tunnel connection, live test, scanning or firewall change. Await Mark Complete & Next and Section 17. Platform status not verified.
