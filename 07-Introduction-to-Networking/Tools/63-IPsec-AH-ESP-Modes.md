# IPsec AH, ESP and modes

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
