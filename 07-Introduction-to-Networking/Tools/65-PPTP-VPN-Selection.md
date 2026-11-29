# PPTP and modern VPN selection

## 6. PPTP — historical VPN
Point-to-Point Tunneling Protocol extends PPP (Point-to-Point Protocol). It encapsulates PPP frames using enhanced GRE over IP and a TCP 1723 control channel (RFC 2637). Historically PPP could carry IP, IPX and NetBEUI via appropriate negotiation. PPTP is encapsulation, not automatically secure encryption. Historically deployed with MS-CHAPv2 password authentication and MPPE (Microsoft Point-to-Point Encryption, RC4-based). MS-CHAPv2 uses DES-based challenge-response and has fundamental weaknesses; increasing password strength is not a reliable remedy for protocol design. The 2012 public demonstrations highlighted practical weaknesses, not a universal measured decline date. PPTP should be retired; choose approved IKEv2/IPsec, OpenVPN or WireGuard. L2TP alone does not encrypt; L2TP/IPsec is distinct. Do not publish credentials or attempt password recovery against real networks.

```mermaid
flowchart LR
 A[PPTP client] -->|TCP 1723 control| B[PPTP server]
 A -->|Enhanced GRE IP 47 carries PPP| B
```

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
