# 07 — Introduction to Networking

**Provider:** Hack The Box Academy
**Status:** Completed — 21/21 documented and HTB module completion confirmed November 29, 2026.
**Badge:** Everything is connected.
**Sections:** 21
**Started:** November 27, 2026

## Lessons
1. [Networking Overview](01-Networking-Overview.md) — full learner-supplied lesson documented; no mandatory question; +10 reward displayed, not confirmed earned.

2. [Network Types](02-Network-Types.md) — full lesson, technical corrections, private IPv4, BGP, LAN/WLAN, VPN, GAN/MAN, PAN/WPAN and IoT; no mandatory question; +10 displayed.

3. [Networking Topologies](03-Networking-Topologies.md) — all eight topologies, physical/logical paths, hardware, failure analysis, STP and CAN; no mandatory question; +10 displayed.

4. [Proxies](04-Proxies.md) — forward, reverse and transparent proxies, TLS, HTTP/SOCKS, defensive monitoring and ten technology guides; no mandatory question; +10 displayed.

5. [Networking Models](05-Networking-Models.md) — OSI, TCP/IP, encapsulation, PDUs, packet analysis and three technology guides; no mandatory question; +10 displayed.

6. [The OSI Model](06-The-OSI-Model.md) — layer services, peer communication, interoperability, reliability and layered diagnostics; no mandatory question shown.

7. [The TCP/IP Model](07-The-TCP-IP-Model.md) — four layers, addressing, routing, TCP reliability, ports, DNS and three technical guides; no mandatory question; +10 displayed.

8. [Network Layer](08-Network-Layer.md) — addressing, routing, IPv4/IPv6, IPsec, ICMP, IGMP, RIP, OSPF; five guides and visual companion; +10 displayed.

9. [IP Addresses](09-IP-Addresses.md) — IPv4, binary, subnet masks, network/gateway/broadcast and CIDR; two guides and visual companion; +10 displayed.

10. [Subnetting](10-Subnetting.md) — network/host bits, equal division, mental subnetting and VLSM; one guide, eight visual panels, two interactive tools; four mandatory questions addressed in chat.

11. [MAC Addresses](11-MAC-Addresses.md) — addressing, IEEE allocation, ARP and defensive analysis; three technical guides, eight panels, two offline demonstrations; +10 displayed.

12. [IPv6 Addresses](12-IPv6-Addresses.md) — addressing, compression, prefixes, dual stack and SLAAC; three guides, eight visual panels and two offline demonstrations.

13. [Networking Key Terminology](13-Networking-Key-Terminology.md) — all 44 supplied terms, four technical guides, ten visual panels and two offline reference views.

14. [Common Protocols](14-Common-Protocols.md) — corrected service identifiers, TCP/UDP, ICMP and VoIP; four guides, eight panels, four offline views.

15. [Wireless Networks](15-Wireless-Networks.md) — RF, association, WEP/WPA, enterprise authentication and hardening; four guides, eight panels, three offline views.

16. [Virtual Private Networks](16-Virtual-Private-Networks.md) — remote access, IPsec modes, IKEv2/NAT-T and legacy PPTP; three guides, eight panels, three offline views.

17. [Vendor Specific Information](17-Vendor-Specific-Information.md) — Cisco IOS, VLANs, 802.1Q, VXLAN, CDP and STP; five guides, ten panels, three offline views.

18. [Key Exchange Mechanisms](18-Key-Exchange-Mechanisms.md) — DH, RSA, ECDH/ECDSA, IKE and PSK; four guides, ten panels, four offline views.

19. [Authentication Protocols](19-Authentication-Protocols.md) — all 19 entries, authentication, federation and enterprise identity; five guides, ten panels, four offline views.

20. [TCP/UDP Connections](20-TCP-UDP-Connections.md) — packet structure, fragmentation, traceroute, TCP/UDP and spoofing defenses; four guides, ten panels, four offline views.

21. [Cryptography](21-Cryptography.md) — symmetric/public-key encryption, DES/3DES/AES, all six cipher modes; four guides, ten panels, three offline views.

The numbered lesson includes expanded technical explanations, original Mermaid network diagrams, worked subnet calculations, command output interpretation, security policy matrices, project architecture and official references.

## Supplemental guides
- [Network diagnostics and DNS](Tools/01-Network-Diagnostics.md)
- [Network segmentation, ACLs and firewalls](Tools/02-Network-Segmentation.md)
- [Suricata](Tools/03-Suricata.md)
- [Snort 3](Tools/04-Snort.md)
- [Impacket](Tools/05-Impacket.md)

- [BGP and FRRouting](Tools/06-BGP-FRRouting.md)
- [LAN, WLAN and Wi-Fi security](Tools/07-LAN-WLAN.md)
- [VPN architecture](Tools/08-VPN-Architecture.md)
- [OpenVPN](Tools/09-OpenVPN.md)
- [TLS remote access and Pwnbox](Tools/10-TLS-VPN-Pwnbox.md)
- [Bluetooth and WPAN](Tools/11-Bluetooth-WPAN.md)
- [Zigbee](Tools/12-Zigbee.md)
- [Z-Wave](Tools/13-Z-Wave.md)
- [Insteon](Tools/14-Insteon.md)

- [Network hardware and NICs](Tools/15-Network-Hardware-NICs.md)
- [Shared media, CSMA/CD and Token Ring](Tools/16-Shared-Medium-Token-Ring.md)
- [STP and RSTP](Tools/17-STP-RSTP.md)
- [CAN and SocketCAN](Tools/18-CAN-SocketCAN.md)
- [Topology documentation and Wireshark](Tools/19-Topology-Documentation-Wireshark.md)

- [Burp Suite](Tools/20-Burp-Suite.md)
- [HTTP proxies and Squid](Tools/21-HTTP-Proxies-Squid.md)
- [NGINX reverse proxy](Tools/22-NGINX-Reverse-Proxy.md)
- [Cloudflare](Tools/23-Cloudflare.md)
- [ModSecurity and OWASP CRS](Tools/24-ModSecurity-OWASP-CRS.md)
- [SOCKS and OpenSSH](Tools/25-SOCKS-OpenSSH.md)
- [Chisel](Tools/26-Chisel.md)
- [ptunnel / ptunnel-ng](Tools/27-Ptunnel.md)
- [sshuttle](Tools/28-sshuttle.md)
- [Sysmon and DNS monitoring](Tools/29-Sysmon-DNS-Monitoring.md)

- [OSI and TCP/IP models](Tools/30-OSI-TCP-IP-Models.md)
- [TCP, UDP and ICMP](Tools/31-TCP-UDP-ICMP.md)
- [Encapsulation and Wireshark packet analysis](Tools/32-Packet-Encapsulation-Wireshark.md)

- [OSI layered troubleshooting](Tools/33-OSI-Layered-Troubleshooting.md)

- [IPv4 addressing, CIDR and routing](Tools/34-IPv4-CIDR-Routing.md)
- [TCP reliability and flow control](Tools/35-TCP-Reliability-Flow-Control.md)
- [DNS name resolution and diagnostics](Tools/36-DNS-Name-Resolution.md)

- [IPv6 network layer](Tools/37-IPv6-Network-Layer.md)
- [IPsec](Tools/38-IPsec.md)
- [IGMP and multicast](Tools/39-IGMP-Multicast.md)
- [RIP](Tools/40-RIP.md)
- [OSPF](Tools/41-OSPF.md)

- [Binary IPv4 addressing](Tools/42-Binary-IPv4-Addressing.md)
- [Subnet masks and CIDR calculation](Tools/43-Subnet-Masks-CIDR-Calculator.md)

- [Mental subnetting and VLSM](Tools/44-Mental-Subnetting-VLSM.md)

- [MAC addressing and IEEE allocation](Tools/45-MAC-Addressing.md)
- [ARP defensive analysis](Tools/46-ARP-Defensive-Analysis.md)
- [TShark offline packet analysis](Tools/47-TShark.md)

- [IPv6 notation and compression](Tools/48-IPv6-Notation.md)
- [SLAAC, DHCPv6 and interface identifiers](Tools/49-SLAAC-DHCPv6.md)
- [IPv6 prefix planning and dual stack](Tools/50-IPv6-Prefixes-Dual-Stack.md)

- [Network services and secure replacements](Tools/51-Network-Services-Security.md)
- [Wireless authentication and AAA](Tools/52-Wireless-Authentication-AAA.md)
- [Switching, routing and redundancy](Tools/53-Routing-Switching-Redundancy.md)
- [Web, messaging and industrial technology](Tools/54-Web-Messaging-Industrial-Terminology.md)

- [TCP and UDP transport](Tools/55-TCP-UDP-Transport.md)
- [Common service identifiers](Tools/56-Common-Service-Identifiers.md)
- [ICMP, TTL and traceroute](Tools/57-ICMP-TTL-Traceroute.md)
- [VoIP and SIP](Tools/58-VoIP-SIP.md)

- [IEEE 802.11 wireless fundamentals](Tools/59-80211-Wireless-Fundamentals.md)
- [WEP, WPA and wireless encryption](Tools/60-WEP-WPA-Wireless-Encryption.md)
- [Enterprise Wi-Fi and EAP-TLS](Tools/61-Enterprise-WiFi-EAP-TLS.md)
- [Wireless hardening and PMF](Tools/62-Wireless-Hardening-PMF.md)

- [IPsec AH, ESP and modes](Tools/63-IPsec-AH-ESP-Modes.md)
- [IKEv2, security associations and NAT traversal](Tools/64-IKEv2-NAT-Traversal.md)
- [PPTP and modern VPN selection](Tools/65-PPTP-VPN-Selection.md)

- [Cisco IOS management](Tools/66-Cisco-IOS-Management.md)
- [VLANs and IEEE 802.1Q](Tools/67-VLAN-8021Q.md)
- [VLAN interfaces and packet analysis](Tools/68-VLAN-NIC-Wireshark.md)
- [VLAN hardening](Tools/69-VLAN-Hardening.md)
- [VXLAN, CDP and STP](Tools/70-VXLAN-CDP-STP.md)

- [Diffie-Hellman and authenticated agreement](Tools/71-Diffie-Hellman-Key-Agreement.md)
- [RSA encryption and signatures](Tools/72-RSA-Cryptography.md)
- [ECDH and ECDSA](Tools/73-ECDH-ECDSA.md)
- [IKE modes and PSK](Tools/74-IKE-Modes-PSK.md)

- [Kerberos and SRP](Tools/75-Kerberos-SRP.md)
- [TLS, SSH, HTTPS and PKI](Tools/76-TLS-SSH-HTTPS-PKI.md)
- [OAuth, OIDC, SAML and SSO](Tools/77-OAuth-OIDC-SAML-SSO.md)
- [MFA, FIDO and passkeys](Tools/78-MFA-FIDO-Passkeys.md)
- [PAP, CHAP and enterprise EAP](Tools/79-PAP-CHAP-EAP.md)

- [IPv4 packet structure and fragmentation](Tools/80-IPv4-Packet-Fragmentation.md)
- [Record Route and traceroute](Tools/81-Record-Route-Traceroute.md)
- [TCP and UDP headers and state](Tools/82-TCP-UDP-Headers-State.md)
- [Spoofing prevention and packet diagnostics](Tools/83-Spoofing-Defense-Diagnostics.md)

- [Symmetric and public-key cryptography](Tools/84-Symmetric-Public-Key-Cryptography.md)
- [DES, 3DES and AES](Tools/85-DES-3DES-AES.md)
- [Block cipher modes](Tools/86-Block-Cipher-Modes.md)
- [AEAD and key management](Tools/87-AEAD-Key-Management.md)

## Final completion

**Completion verified — November 29, 2026:** The learner supplied an HTB Academy completion-page screenshot explicitly stating “Congratulations, you completed this module!” for Introduction to Networking and displaying the earned badge “Everything is connected.” The page identifies Fundamental, Tier 0 and 290 module XP. All 21 sections are now confirmed complete at module level, bringing the cumulative confirmed total to seven modules and 115 sections. Individual question submissions and reward transactions were not separately audited. Portfolio totals remain 112 full lesson notes plus one assessment record, 87 networking guides, 206 original visual panels and 54 offline interactive demonstrations/views.

Next: [08 — Getting Started](../08-Getting-Started/README.md).

## Historical documentation checkpoints (superseded by final completion)
Six prior modules completed, 94 platform sections confirmed, 91 prior full lesson notes plus one assessment record. Sections 1–2 of Module 07 are studied and documented, bringing full notes to 93. Learner advanced to Section 2; Section 1 platform completion not separately confirmed. Section 2 has nine additional guides (14 total for module), original diagrams, full explanations and technical corrections. No mandatory question, lab, installation or learner execution shown. +10 Section 2 reward displayed, not confirmed earned. Learner advanced to Section 3; Section 2 completion not separately confirmed.

Section 3 Networking Topologies fully documented from learner-supplied lesson: physical/logical topology, connections and nodes, all eight topology types, mesh calculations, STP, CAN technical clarifications, original diagrams and five new technology guides (19 total for Module 07). Six modules and 94 previously confirmed HTB sections; 94 full lesson notes plus one assessment record. Learner advanced beyond Sections 1–2 without separate completion evidence. No mandatory question, required lab or installation in Section 3. +10 displayed, not confirmed earned. Learner advanced to Section 4; Section 3 completion not separately confirmed.

Section 4 Proxies fully documented from learner-supplied content: forward/reverse and explicit/interception proxies, HTTP CONNECT, SOCKS, TLS inspection, Burp Suite, Cloudflare, ModSecurity/OWASP CRS, proxy-aware applications, DNS/C2 defensive context, and SSH/Chisel/ptunnel/sshuttle concepts. Ten new individual technology guides (29 total in Module 07). Six completed modules and 94 previously confirmed HTB sections; 95 full lesson notes plus one assessment record. Learner advanced beyond Sections 1–3 without separate completion evidence. No mandatory question or practical lab; +10 displayed, not confirmed earned. No tool installation, live testing or tunnel deployment performed. Learner advanced to Section 5; Section 4 completion not separately confirmed.

Section 5 Networking Models fully documented from learner-supplied content: seven OSI layers, four TCP/IP layers, PDU terminology, encapsulation/decapsulation, TCP handshake, worked frame-size and MTU/MSS examples, packet analysis and layered diagnostics. Three new individual technology guides (32 total in Module 07). Six completed modules and 94 previously confirmed HTB sections; 96 full lesson notes plus one assessment record. Learner advanced beyond Sections 1–4 without separate completion evidence. No mandatory question, practical lab or required installation; +10 displayed, not confirmed earned. No installation, capture or command execution performed. Learner advanced to Section 6; Section 5 completion not separately confirmed.

Section 6 The OSI Model fully documented from learner-supplied content: interoperability, seven layer responsibilities, application-oriented/transport-oriented grouping, adjacent-layer services and interfaces, peer communication, sender/receiver processing, reliability/security/performance and original layered diagnostic examples. One new technical guide (33 total for Module 07); existing OSI, transport and Wireshark guides cross-linked. Six completed modules and 94 previously confirmed HTB sections; 97 full lesson notes plus one assessment record. Learner advanced beyond Sections 1–5 without separate completion evidence. No mandatory question or exercise in supplied text; reward and completion control not included in excerpt. No new installation, capture or command execution performed. Learner advanced to Section 7; Section 6 completion not separately confirmed.

Section 7 The TCP/IP Model fully documented from learner-supplied content: four-layer model, OSI mapping, logical addressing, CIDR and historical classes, longest-prefix routing, TCP error recovery/flow/congestion control, port multiplexing and DNS name resolution. Three new technical guides (36 total for Module 07), original diagrams, Python example and command references. Six completed modules and 94 previously confirmed HTB sections; 98 full lesson notes plus one assessment record. Learner advanced beyond Sections 1–6 without separate completion evidence. No mandatory question or exercise; +10 displayed, not confirmed earned. No installation, live query or command execution performed. Learner advanced to Section 8; Section 7 completion not separately confirmed.

Section 8 Network Layer fully documented: logical addressing, packet forwarding, TTL/Hop Limit, routing/control plane, IPv4/IPv6, IPsec, ICMP, IGMP, RIP, OSPF and worked path selection. Five new technical guides (41 total for Module 07), 10 new original SVG panels and two offline demonstrations (88 panels across eight atlases, 15 demonstrations in two HTML files overall). Six completed modules, 94 previously confirmed HTB sections, 99 full lesson notes plus one assessment record. Learner advanced beyond Section 7 without separate completion evidence. No mandatory question or lab; +10 displayed, not confirmed earned. No live execution or installation; assets read-back verification separate from browser testing. Learner advanced to Section 9; Section 8 completion not separately confirmed.

Section 9 IP Addresses fully documented: MAC/IP distinction, IPv4 structure, historical classes, binary conversion, masks, network and gateway addresses, broadcast, CIDR, AND calculations, /31 and /32 exceptions and equal subnet division. Two new technical guides (43 total in Module 07), 10 SVG panels and three offline demonstrations (98 panels in nine atlases and 18 demonstrations across three HTML files overall). Six completed modules, 94 previously confirmed HTB sections, 100 full lesson notes plus one assessment record. Learner advanced beyond Section 8 without separate completion evidence. No mandatory questions or lab; +10 displayed, not confirmed earned. No network tests or installation; file read-back is separate from browser testing. Learner advanced to Section 10; Section 9 completion not separately confirmed.

Section 10 Subnetting fully documented: network/host bits, network and broadcast boundaries, host capacity, equal subnet division, mental subnetting, cross-octet calculations and VLSM. One new technical guide (44 total in Module 07), eight SVG panels and two offline demonstrations (106 panels across ten atlases, 20 demonstrations across four HTML files). Six completed modules, 94 previously confirmed HTB sections, 101 full lesson notes plus one assessment record. Learner advanced beyond Section 9 without separately confirmed completion. Four mandatory questions solved in chat; exact assessment input and answers omitted from public documentation, equivalent independent examples included. +80 question points and +10 section reward displayed, not confirmed earned. No live tests or installations; browser functionality not independently verified. Learner advanced to Section 11; Section 10 completion and answer acceptance not separately confirmed.

Section 11 MAC Addresses fully documented: hexadecimal/binary representation, IEEE allocation, I/G and U/L flags, unicast/multicast/broadcast, switching, routed frames, ARP request/reply and cache, TShark interpretation and defensive controls. Three new technical guides (47 total in Module 07), eight SVG panels and two offline demonstrations (114 panels across eleven atlases, 22 demonstrations across five HTML files). Six completed modules, 94 previously confirmed HTB sections, 102 full lesson notes plus one assessment record. Learner advanced beyond Section 10; acceptance of prior four answers not separately confirmed. No mandatory questions or lab; +10 displayed not confirmed earned. No live network operations or installation; browser rendering/functionality not independently tested. Learner advanced to Section 12; Section 11 completion not separately confirmed.

Section 12 IPv6 Addresses supplied excerpt fully documented: 128-bit addressing, dual stack, address types, hexadecimal, RFC 5952 notation, prefix allocation, SLAAC, DHCPv6, interface identifiers and defensive considerations. Three new technical guides (50 total in Module 07), eight SVG panels and two offline demonstrations (122 panels across twelve atlases, 24 demonstrations across six HTML files). Six completed modules, 94 previously confirmed HTB sections, 103 full lesson notes plus one assessment record. Learner advanced beyond Section 11 without separate completion evidence. No mandatory questions in supplied excerpt; platform status not confirmed. No live network operations or installation; browser rendering/functionality not independently tested. Learner advanced to Section 13; Section 12 completion not separately confirmed.

Section 13 Networking Key Terminology supplied excerpt fully documented: all 44 terms grouped into seven categories, conventional port/protocol identifiers, security corrections, examples, diagnostic commands and project architecture. Four new technical guides (54 total in Module 07), ten SVG panels and two offline reference views (132 panels across thirteen atlases, 26 interactive demonstrations/views across seven HTML files). Six completed modules, 94 previously confirmed HTB sections, 104 lesson notes plus one assessment record. Learner advanced beyond Section 12 without separate completion evidence. No mandatory questions in supplied excerpt; platform completion not confirmed. No live tests or installations; browser rendering/functionality not independently tested. Learner advanced to Section 14; previous completion not separately confirmed.

Section 14 Common Protocols fully documented: TCP and UDP, handshake/flags, all 65 source service-table rows (54 consolidated entries), corrected transport identifiers, ICMPv4/v6, TTL and traceroute, VoIP/SIP methods and defensive disclosure review. Four new technical guides (58 total in Module 07), eight SVG panels and four offline views (140 panels across fourteen atlases, 30 interactive demonstrations/views across eight HTML files). Six completed modules, 94 previously confirmed HTB sections, 105 lesson notes plus one assessment record. Learner advanced beyond Section 13 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation or live network operations; browser functionality not independently tested. Learner advanced to Section 15; previous completion not separately confirmed.

Section 15 Wireless Networks fully documented: RF and WLAN/WWAN, 802.11 association, SSID/BSSID, historical WEP authentication and CRC/IV corrections, WPA2/WPA3, EAP/LEAP/PEAP/EAP-TLS, RADIUS/TACACS+ (including RFC 9887), disassociation and PMF, defensive hardening and local diagnostics. Four new technical guides (62 total in Module 07), eight SVG panels and three offline views (148 panels across fifteen atlases, 33 interactive demonstrations/views across nine HTML files). Six completed modules, 94 previously confirmed HTB sections, 106 lesson notes plus one assessment record. Learner advanced beyond Section 14 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation or live network operations; browser functionality not independently tested. Learner advanced to Section 16; previous completion not separately confirmed.

Section 16 Virtual Private Networks fully documented: remote access and site-to-site, VPN requirements, split/full tunnel routing, IPsec AH/ESP and transport/tunnel modes, security associations, IKEv2 and NAT traversal, firewall identifiers, PPTP legacy weaknesses, modern alternatives, diagnostics and project applications. Three new technical guides (65 total in Module 07), eight SVG panels and three offline views (156 panels across sixteen atlases, 36 interactive demonstrations/views across ten HTML files). Six completed modules, 94 previously confirmed HTB sections, 107 lesson notes plus one assessment record. Learner advanced beyond Section 15 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation, tunnel connection or live network operations; browser functionality not independently tested. Learner advanced to Section 17; previous completion not separately confirmed.

Section 17 Vendor Specific Information fully documented: Cisco IOS features and CLI/password protection, XQ departmental VLANs, membership and access/trunk ports, ISL and IEEE 802.1Q, Linux/Windows VLAN adapters, offline Wireshark/TShark, DTP and stacked-tag isolation risks and defenses, VXLAN, CDP and RSTP interpretation. Five new technical guides (70 total in Module 07), ten SVG panels and three offline views (166 panels across seventeen atlases, 39 interactive demonstrations/views across eleven HTML files). Six completed modules, 94 previously confirmed HTB sections, 108 lesson notes plus one assessment record. Learner advanced beyond Section 16 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation, live capture, attack or configuration changes; browser functionality not independently tested. Learner advanced to Section 18; previous completion not separately confirmed.

Section 18 Key Exchange Mechanisms fully documented: DH mathematics and authenticated agreement, RSA arithmetic and standardized schemes, ECDH/ECDHE and ECDSA, key derivation and forward secrecy, historical IKEv1 Main/Aggressive Mode, IKEv2 and PSK, TLS 1.3 and project applications. Four new technical guides (74 total in Module 07), ten SVG panels and four offline views (176 panels across eighteen atlases, 43 interactive demonstrations/views across twelve HTML files). Six completed modules, 94 previously confirmed HTB sections, 109 lesson notes plus one assessment record. Learner advanced beyond Section 17 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation, live network operations or real key generation; browser functionality not independently tested. Learner advanced to Section 19; previous completion not separately confirmed.

Section 19 Authentication Protocols fully documented: all 19 supplied entries, AAA, Kerberos tickets, SRP, TLS versus SSH, PKI, OAuth/OIDC/SAML/SSO, MFA and FIDO passkeys, PAP/CHAP, LEAP/PEAP/EAP-TLS, diagnostics and project applications. Five new technical guides (79 total in Module 07), ten SVG panels and four offline views (186 panels across nineteen atlases, 47 interactive demonstrations/views across thirteen HTML files). Six completed modules, 94 previously confirmed HTB sections, 110 lesson notes plus one assessment record. Learner advanced beyond Section 18 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation, live authentication, network operation or configuration change; browser functionality not independently tested. Learner advanced to Section 20; previous completion not separately confirmed.

Section 20 TCP/UDP Connections fully documented: TCP/UDP properties, IPv4 header and payload, fragmentation and MTU, IP ID interpretation and source example, Record Route, UDP/TCP/ICMP traceroute, TCP fields and sequence/ACK arithmetic, UDP header, blind spoofing defensive context, diagnostics and project applications. Four new technical guides (83 total in Module 07), ten SVG panels and four offline views (196 panels across twenty atlases, 51 interactive demonstrations/views across fourteen HTML files). Six completed modules, 94 previously confirmed HTB sections, 111 lesson notes plus one assessment record. Learner advanced beyond Section 19 without separate completion evidence. No mandatory questions; +10 displayed, not confirmed earned. No installation, live capture, spoofing or network changes; browser functionality not independently tested. Learner advanced to Section 21; previous completion not separately confirmed.

Section 21 Cryptography fully documented: symmetric/public-key and hybrid encryption, DES Feistel and 3DES EDE, AES rounds and key sizes, all six cipher modes ECB/CBC/CFB/OFB/CTR/GCM, nonce and authentication requirements, Python and local Web Crypto examples, legacy retirement and project security. Four new technical guides (87 total in Module 07), ten SVG panels and three offline views (206 panels across twenty-one atlases, 54 interactive demonstrations/views across fifteen HTML files). All 21 supplied networking sections documented; 112 full lesson notes plus one assessment record repository-wide. Six prior modules and 94 platform sections previously confirmed; 115 platform sections and seven completed modules would follow confirmation of all 21 networking sections. Final +10 displayed, not confirmed earned. Section 10 answers addressed in chat, acceptance not separately confirmed. No mandatory question in final lesson. No installation, live network operation or changes to applications. Browser functionality not independently tested. Await final Mark Complete and HTB completion evidence; then select next module (Getting Started is a candidate) and use fresh-chat handoff. Official source: https://academy.hackthebox.com/course/preview/introduction-to-networking. Follow [study workflow](../STUDY-WORKFLOW.md).

## Visual coverage audit — November 27, 2026

Sections 1–7 of this module were read back and reviewed for visual coverage. The existing Mermaid diagrams and written explanations were preserved; additional static visual references were added to each numbered lesson. Section 7 now embeds the repository-owned [UniTrack communication architecture SVG](Assets/07-UniTrack-Communication-Architecture.svg), recreated from the learner's screenshot with the same four blocks and labels. Interactive examples are represented by static states, formulae and worked results. External photographs are not copied without verified reuse rights. This is a Module 07 Sections 1–7 audit, not an exhaustive verification of exact chat images or the earlier six modules.

## Complete visual learning library

[Open original visual library](Assets/README.md): twenty-one standalone SVG atlases with 206 panels, plus fifteen offline HTML companions containing 54 interactive demonstrations/views. Each numbered lesson embeds its atlas; the existing Mermaid diagrams, detailed explanations and separate technical guides are preserved. These are original recreations, not exact exports of chat UI or external photos.
