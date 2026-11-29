# Section 13 — Networking Key Terminology

Source: learner-supplied HTB Academy Section 13, [official module](https://academy.hackthebox.com/course/preview/introduction-to-networking). All 44 supplied terms explained in original English. Categories, identifiers, defenses, examples and technical corrections are supplemental, not verbatim course text. Not every term is a protocol. No mandatory questions in supplied excerpt.

## 1. Technology map

```mermaid
flowchart TD
 N[Networking terminology]
 N --> G0[Wireless security and authentication]
 N --> G1[Remote access, file and resource sharing]
 N --> G2[Email, news, voice and time]
 N --> G3[Routing, switching and availability]
 N --> G4[Management, security and industrial systems]
 N --> G5[VPN, cryptography and encapsulation]
 N --> G6[Web protocols, development and resource identifiers]
```

## 2. Wireless security and authentication

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| WEP | Wired Equivalent Privacy | Obsolete RC4-based wireless protection; weak IV handling and integrity. | 802.11 link layer; no port | Retire; WPA3 or properly configured WPA2/AES-CCMP. | Legacy access point inventory. |
| WPA | Wi-Fi Protected Access | Wireless security family; original WPA commonly used TKIP, WPA2/WPA3 differ. | 802.11; no port | Prefer WPA3 or WPA2/AES-CCMP; disable obsolete modes. | Campus Wi-Fi admission. |
| TKIP | Temporal Key Integrity Protocol | Legacy per-packet key mixing and integrity mechanism based on RC4. | 802.11; no port | Retire TKIP. | Review approved AP configuration. |
| EAP | Extensible Authentication Protocol | Authentication framework, not a single authentication algorithm. | EAPOL on LAN; may be carried by RADIUS | Prefer EAP-TLS and certificate validation where feasible. | Enterprise Wi-Fi login. |
| LEAP | Lightweight Extensible Authentication Protocol | Legacy Cisco password-based EAP method. | EAP method; no dedicated port | Retire; use supported strong EAP methods. | Legacy wireless audit. |
| PEAP | Protected Extensible Authentication Protocol | TLS tunnel for an inner EAP authentication exchange; not the data-plane cipher. | EAP method; no dedicated port | Validate server certificate and inner method; consider EAP-TLS. | Enterprise Wi-Fi authentication. |

## 3. Remote access, file and resource sharing

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| SSH | Secure Shell | Encrypted remote login, command execution and secure channels; SFTP uses SSH. | TCP 22 | Verify host keys; use key authentication and least privilege. | Authorized Linux administration. |
| FTP | File Transfer Protocol | Separate control and data connections for transferring files. | TCP 21 control; TCP 20 classic active data; passive dynamic ports | Plain FTP lacks encryption; prefer SFTP or correctly configured FTPS. | Legacy file transfer inventory. |
| SMB | Server Message Block | Network file, printer and other resource sharing. | TCP 445 modern; TCP 139 legacy NetBIOS session | Disable SMB1; use supported SMB3 signing/encryption and restrict access. | Windows share. |
| NFS | Network File System | Remote filesystem access; versions differ in RPC and security. | TCP 2049 common NFSv4; older versions may use RPC 111 and additional ports | Restrict exports; use strong authentication such as Kerberos where appropriate. | Linux shared storage. |
| RSH | Remote Shell | Legacy remote command execution, distinct from SSH. | TCP 514 (shell) | No modern confidentiality or strong trust; retire in favor of SSH. | Legacy Unix service review. |

## 4. Email, news, voice and time

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| SMTP | Simple Mail Transfer Protocol | Transfers mail between servers and submits outgoing mail; IMAP/POP retrieve mailbox messages. | TCP 25 relay; 587 submission; 465 implicit TLS submission | Use authenticated submission and TLS; restrict relay. | Application sends notification email. |
| NNTP | Network News Transfer Protocol | Distributes and retrieves Usenet newsgroup messages. | TCP 119; 563 implicit TLS | Use TLS and authorized access; niche service. | News reader. |
| SIP | Session Initiation Protocol | Signaling to establish, modify and terminate sessions; media often uses RTP. | UDP/TCP 5060; TCP 5061 commonly TLS | Protect signaling and media (e.g. TLS and SRTP); authenticate users. | IP phone call signaling. |
| VoIP | Voice over Internet Protocol | Technology for transporting voice over IP; not one protocol. | No single port; SIP/RTP often used | Strong credentials, secure media, segmentation and monitoring. | Help desk IP telephony. |
| NTP | Network Time Protocol | Synchronizes system clocks; essential for event correlation and certificate validity. | UDP 123 | Restrict permitted peers; use NTS where supported. | Consistent audit timestamps. |

## 5. Routing, switching and availability

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| VLAN | Virtual Local Area Network | Logical Layer 2 broadcast domain; IEEE 802.1Q tags can distinguish VLANs on trunks. | 802.1Q EtherType 0x8100; not a TCP/UDP port | Restrict trunks; route between VLANs with policy. | Separate student and scanner traffic. |
| VTP | VLAN Trunking Protocol | Cisco protocol for distributing VLAN configuration across switches; not the same as 802.1Q tagging. | Layer 2 Cisco protocol | Control domains, versions and authorized updates; disable if unnecessary. | Managed switch VLAN inventory. |
| RIP | Routing Information Protocol | Distance-vector IGP using hop count; 15 reachable maximum, 16 unreachable. | UDP 520 RIPv2; UDP 521 RIPng | Restrict updates; prefer suitable modern IGP for larger networks. | Small routed network. |
| OSPF | Open Shortest Path First | Link-state IGP using SPF and interface costs. | IP protocol 89 | Control neighbors and authentication; monitor changes. | Campus routing. |
| IGRP | Interior Gateway Routing Protocol | Legacy Cisco distance-vector IGP, predecessor to EIGRP. | IP protocol 9 | Retire unsupported legacy deployment. | Historical routing study. |
| EIGRP | Enhanced Interior Gateway Routing Protocol | Advanced distance-vector IGP using DUAL; documented in informational RFC 7868. | IP protocol 88 | Restrict neighbors and authenticate where supported. | Enterprise route convergence. |
| CDP | Cisco Discovery Protocol | Cisco Layer 2 neighbor discovery; advertises device/interface information. | Layer 2; no port | Disable on unnecessary/untrusted interfaces; LLDP is a standards-based alternative. | Authorized switch inventory. |
| HSRP | Hot Standby Router Protocol | Cisco first-hop redundancy using shared virtual gateway and active/standby roles. | UDP 1985 IPv4; implementations/IPv6 differ | Control participant membership; monitor role changes. | Redundant campus gateway. |
| VRRP | Virtual Router Redundancy Protocol | First-hop redundancy through a virtual router and active/backup election; not general IP assignment. | IP protocol 112 | Restrict local participants and monitor failover. | Standards-based redundant gateway. |
| STP | Spanning Tree Protocol | Prevents Layer 2 loops by selecting loop-free active topology; RSTP accelerates convergence. | Layer 2 BPDUs; no port | Use approved root placement, BPDU Guard and monitoring. | Redundant switch links. |

## 6. Management, security and industrial systems

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| SNMP | Simple Network Management Protocol | Queries device management information and sends notifications. | UDP 161 queries; UDP 162 notifications common | Prefer SNMPv3 authPriv and least-privilege views. | Monitor switch interface counters. |
| TACACS | Terminal Access Controller Access-Control System | Historical family; modern TACACS+ centralizes network device administration AAA. | TCP 49 TACACS+; distinct from historical TACACS | Protect management path; RFC 8907 body obfuscation is not modern encryption. | Administrator login to router. |
| SMS | Systems Management Server | Historical Microsoft endpoint management product; predecessor to Configuration Manager; not text messaging here. | Product, no single protocol port | Use supported management platforms and patch policy. | Legacy endpoint inventory. |
| MBSA | Microsoft Baseline Security Analyzer | Retired Microsoft patch and configuration assessment utility. | Software, no single port | Use supported update compliance and security baseline tools. | Windows baseline review. |
| SCADA | Supervisory Control and Data Acquisition | Industrial monitoring/control architecture involving supervisory software, HMIs, PLCs and field devices. | Architecture; no single port | Safety-first segmentation, asset inventory, approved passive monitoring; no unauthorized testing. | Water treatment monitoring conceptual. |

## 7. VPN, cryptography and encapsulation

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| PGP | Pretty Good Privacy | Encryption and digital signature software family; OpenPGP specifies interoperable formats. | Data format/software; no fixed port | Verify keys, protect private keys and distinguish encryption from signatures. | Encrypt or sign a file. |
| VPN | Virtual Private Network | Private logical connectivity over shared infrastructure; encryption depends on technology. | No single protocol or port | Use approved authenticated encrypted VPN and least privilege. | HTB authorized VPN or office remote access. |
| IPsec | Internet Protocol Security | Network-layer security suite; ESP may provide confidentiality/integrity; AH does not encrypt. | ESP IP 50; AH IP 51 | Modern approved algorithms, authentication and key management. | Site-to-site tunnel. |
| PPTP | Point-to-Point Tunneling Protocol | Legacy PPP tunneling using TCP control and enhanced GRE; security historically weak. | TCP 1723 and IP protocol 47 | Retire; use approved modern VPN. | Legacy VPN inventory. |
| NAT | Network Address Translation | Translates network addresses; NAPT/PAT additionally translates ports for many-to-one sharing. | Mechanism; no fixed port | Not a substitute for firewall or authorization. | Home gateway shares public IPv4. |
| IKE | Internet Key Exchange | Authenticates peers and negotiates keys and security associations for IPsec. | UDP 500; UDP 4500 NAT traversal common | Prefer IKEv2 with strong peer authentication and approved proposals. | IPsec tunnel establishment. |
| GRE | Generic Routing Encapsulation | Encapsulates packets inside other packets; no inherent encryption or authentication. | IP protocol 47 (not TCP/UDP 47) | Protect with IPsec where confidentiality/authentication required. | Routed tunnel between approved sites. |

## 8. Web protocols, development and resource identifiers

| Term | Full name | Function | Conventional identifier | Security and operational note | Example |
|---|---|---|---|---|---|
| HTTP | Hypertext Transfer Protocol | Request/response application protocol; HTTPS protects HTTP using TLS. | TCP 80 HTTP; TCP 443 HTTPS, UDP 443 often HTTP/3 | Use HTTPS, secure sessions and application authorization. | UniTrack API request. |
| CRLF | Carriage Return Line Feed | Two control characters CR (0x0D) LF (0x0A), used for line endings e.g. HTTP/1.1 header lines. | Text convention, no port | Validate header values; prevent injection; use framework parsers. | Inspect HTTP/1.1 formatting. |
| AJAX | Asynchronous JavaScript and XML | Browser technique for asynchronous requests, commonly JSON today, often fetch or XMLHttpRequest. | Uses HTTP(S); no separate port | Server-side authorization, CSRF controls, validate responses. | ProTrack-MX loads data without page reload. |
| ISAPI | Internet Server Application Programming Interface | Microsoft IIS native extension/filter API, not a network protocol. | Software API, no dedicated port | Prefer supported application architectures; maintain legacy extensions. | Legacy IIS application inventory. |
| URI | Uniform Resource Identifier | Syntax for identifying a resource, including names and locators. | Identifier syntax, no port itself | Parse using library; validate schemes/hosts in security-sensitive contexts. | urn:isbn:9780131103627. |
| URL | Uniform Resource Locator | URI identifying a resource through its location/access mechanism. | Identifier syntax; scheme may imply service port | Validate redirects and origins; HTTPS does not establish user authorization. | https://example.org/api/items. |

## 9. Technical corrections and distinctions

- WEP, TKIP, LEAP, PPTP and RSH are legacy/insecure choices; a tunnel is not necessarily encrypted. VPN is a category, GRE encapsulates without encryption, IPsec protects according to selected SA, IKE negotiates those SAs.
- SMTP transports mail, including delivery between servers; mailbox retrieval is normally IMAP/POP. HTTP is request/response; HTTPS uses TLS; HTTP/3 uses QUIC. AJAX is a technique and CRLF text characters, not services.
- VLAN creates a logical Layer 2 domain, VTP distributes Cisco VLAN configuration, STP prevents loops; trunk tagging is IEEE 802.1Q. VRRP and HSRP provide first-hop redundancy, not ordinary dynamic IP allocation. EIGRP uses DUAL. IGRP is historical.
- TACACS+ is distinct from original TACACS; its legacy shared-secret body obfuscation is not modern encryption. Protect transport/management network. SMS/MBSA are historical products, SCADA an architecture.
- NAT can be one-to-one; many-to-one port translation is PAT/NAPT. NAT is not inherently a firewall. EAP is an authentication framework, PEAP protects inner authentication, not all wireless traffic.
- Conventional port assignments are hints, not proof of service identity, security, reachability or authorization. IP protocol numbers identify an encapsulated protocol, not TCP/UDP ports. Layer 2 EtherTypes and BPDUs are yet another identifier class.

## 10. Worked architecture examples

```mermaid
flowchart LR
 C[Browser] -->|HTTPS request| A[UniTrack API]
 A -->|Authorized data access| D[Private database]
 A -->|SMTP submission with TLS| M[Mail relay]
 C -->|AJAX fetch| A
```
Browser uses asynchronous HTTP requests for QR validation or dashboard data; HTTP response status is not proof of business authorization. SMTP sends notifications; backend must protect credentials. Database access is only via approved backend. ProTrack-MX uses authenticated HTTPS and RLS, not MAC/IP identity. Actual deployment not checked.

```mermaid
flowchart TD
 S[Student VLAN] --> F[Firewall and routing]
 Q[Scanner VLAN] --> F
 M[Management VLAN] --> F
 F --> A[Approved services]
 M -->|SSH and SNMPv3| R[Managed equipment]
 R -->|NTP| T[Approved time source]
```
Management plane isolated from students. SSH host key validation, SNMPv3 authPriv, NTP clock accuracy and strong administrative AAA support incident response. VLAN itself does not provide end-to-end authorization.

```mermaid
flowchart LR
 H[Client] --> V[Virtual gateway]
 V --> A[Active router]
 V -.- B[Backup router]
 A --> N[Remote network]
 B -.- N
```
VRRP/HSRP active forwarding role; backup takes over after eligible failure. Convergence and interruption vary. STP solves Layer 2 loops; first-hop redundancy solves gateway availability.

```mermaid
flowchart LR
 A[Site A] --> G1[Gateway]
 G1 ==>|IKEv2 negotiates IPsec protection| G2[Gateway]
 G2 --> B[Site B]
```
GRE alone gives encapsulation, not protection; IPsec may protect GRE or IP traffic. PPTP is legacy. No tunnel deployment.

```mermaid
sequenceDiagram
 participant P as IP phone
 participant S as SIP service
 participant Q as Peer
 P->>S: Session signaling
 S->>Q: Session signaling
 P-->>Q: Media (e.g. RTP/SRTP)
```
SIP signaling differs from media; VoIP includes both. Actual media path depends on configuration.

## 11. Read-only and offline tool references

Windows PowerShell:
```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
Get-Service
w32tm /query /status
ssh -V
curl.exe --version
```
Listen lists local TCP listening sockets; UDP has no TCP listening-state equivalent. Get-Service lists local services; w32tm /query /status reports local time service status; -V/--version reports installed version. Do not infer exposed service from listening port alone; bind address, firewall and protocol matter.

Ubuntu WSL2:
```bash
ss -lntu
ip -br link
ip route
ssh -V
curl --version
```
ss -l listening, -n numeric, -t TCP, -u UDP; ip -br brief interface output; ip route shows routes. WSL2 differs from host networking. Illustrative local output: tcp LISTEN 0 128 127.0.0.1:5000 0.0.0.0:*; bound loopback, not necessarily accessible remotely. No commands executed.

Free tools: [OpenSSH](https://www.openssh.com/), [curl](https://curl.se/), [Wireshark](https://www.wireshark.org/download.html), [GnuPG](https://gnupg.org/download/), [FRRouting](https://docs.frrouting.org/), [Samba](https://www.samba.org/), [Net-SNMP](https://www.net-snmp.org/), [FreeRADIUS](https://freeradius.org/), [strongSwan](https://docs.strongswan.org/). Optional Ubuntu package references openssh-client, curl, tshark, gnupg, iproute2; no install needed. See individual guides. Offline Wireshark filters ssh, ftp, smtp, http, smb2, nfs, snmp, ntp, vlan, ospf, vrrp, stp, sip, rtp, eapol, esp, gre, isakmp. Filters depend on dissection and encrypted content; inspect approved existing captures only.

## 12. Original visual and interactive resources

![Networking terminology visual atlas](Assets/13-Networking-Key-Terminology-Visual-Atlas.svg)

[Full-size atlas](Assets/13-Networking-Key-Terminology-Visual-Atlas.svg) — seven category panels and three conceptual diagrams. [Offline terminology explorer](Assets/13-Networking-Key-Terminology-Interactive.html) — searchable glossary and identifier reference (two interactive views). Download and open locally. No network requests. Examples in glossary are illustrative. SVG assets are original recreations, not pixel-identical chat exports.

## 13. Individual technical guides
- [Network services and secure replacements](Tools/51-Network-Services-Security.md)
- [Wireless authentication and AAA](Tools/52-Wireless-Authentication-AAA.md)
- [Switching, routing and redundancy](Tools/53-Routing-Switching-Redundancy.md)
- [Web, messaging and industrial technology](Tools/54-Web-Messaging-Industrial-Terminology.md)
- Existing guides: [IPsec](Tools/38-IPsec.md), [RIP](Tools/40-RIP.md), [OSPF](Tools/41-OSPF.md), [STP/RSTP](Tools/17-STP-RSTP.md), [VPN architecture](Tools/08-VPN-Architecture.md), [TShark](Tools/47-TShark.md).

## 14. Official references
- https://www.iana.org/assignments/service-names-port-numbers
- https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
- https://www.rfc-editor.org/rfc/rfc4251
- https://www.rfc-editor.org/rfc/rfc959
- https://www.rfc-editor.org/rfc/rfc5321
- https://www.rfc-editor.org/rfc/rfc9110
- https://www.rfc-editor.org/rfc/rfc7868
- https://www.rfc-editor.org/rfc/rfc9568
- https://www.rfc-editor.org/rfc/rfc8907
- https://www.rfc-editor.org/rfc/rfc7296
- https://www.rfc-editor.org/rfc/rfc2784
- https://www.rfc-editor.org/rfc/rfc9580
- https://www.rfc-editor.org/rfc/rfc3986
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/mbsa-removal-and-guidance
- https://www.rfc-editor.org/rfc/rfc8915
- https://www.rfc-editor.org/rfc/rfc3748
- https://www.rfc-editor.org/rfc/rfc3261
- https://www.rfc-editor.org/rfc/rfc4301
- https://www.rfc-editor.org/rfc/rfc2637
- https://www.rfc-editor.org/rfc/rfc5905
- https://www.rfc-editor.org/rfc/rfc5531
- https://www.wireshark.org/docs/dfref/

## Checkpoint
All 44 supplied terms covered, with original examples and defensive context. No mandatory questions in supplied excerpt. No installations, probing, packet capture or deployment. Await remaining Section 13 material/questions or Section 14; platform completion not verified.
