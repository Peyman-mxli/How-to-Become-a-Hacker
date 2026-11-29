# Cisco IOS management and password protection

## Cisco IOS and vendor-specific management
Cisco IOS (Internetwork Operating System) operates many Cisco routers/switches; IOS XE, IOS XR, NX-OS are related distinct platforms, not interchangeable command sets. Features depend on hardware, release and licensing. CLI (command-line interface), GUI (where available), APIs and centralized management are options. IPv6 is network-layer addressing; QoS classifies, prioritizes and schedules traffic, not additional bandwidth. VPLS emulates multipoint Layer 2 services over provider networks; VRF separates Layer 3 routing tables. Neither is inherently encryption. OSPF/BGP route traffic; VTP distributes Cisco VLAN configuration; STP prevents Layer 2 loops; DHCP assigns IP configuration; ACLs filter traffic. Separate management plane from ordinary clients.
```mermaid
flowchart TD
 I[Cisco IOS] --> R[OSPF and BGP]
 I --> S[VLAN VTP STP]
 I --> A[ACL SSH AAA]
 I --> V[VRF VPLS QoS IPv6 DHCP]
```
CLI prompt examples: Switch> user EXEC limited operations; Switch# privileged EXEC after authorized enable; Switch(config)# global config after configure terminal; Switch(config-if)# interface config after interface GigabitEthernet0/1; exit goes back one level; end returns to privileged EXEC. Read-only show version, show interfaces status, show vlan brief, show interfaces trunk, show interfaces switchport, show spanning-tree, show cdp neighbors detail, show ip route; supported commands vary. Do not expose real configuration, device IDs or credentials.
| Password concept | Meaning |
|---|---|
| User | Local username credential or line password depending on configured login/AAA |
| Enable password | Legacy privileged EXEC credential; may be cleartext or weakly obfuscated |
| Secret | Keyword for a stored password verifier, not a generic remote-access encryption function |
| Enable secret | Privileged EXEC password verifier; normally preferred to enable password |
Cisco password types vary: type 0 cleartext; type 7 reversible obfuscation, not secure encryption; type 5 salted MD5-based legacy hash; type 8 PBKDF2-SHA-256; type 9 scrypt. Prefer supported strong type 8/9, unique secrets, centralized AAA with MFA where supported, protected backups, restricted management access and SSHv2. Type 6 reversible AES encryption is intended for certain credentials needing recovery, not the same as password hashing. Hashes are not encrypted passwords, and can still be attacked if disclosed. Never commit actual config or password hashes. Telnet TCP 23 sends credentials and session data without modern confidentiality; SSH TCP 22 protects transport with host-key verification. Source shows a Telnet login banner with User Access Verification and Password; banner is a clue, not proof of device/vendor or authorization. Redacted illustrative transcript: Connected to 192.0.2.10; User Access Verification; Password: [not entered]. No connection performed. Prefer SSH, disable unnecessary Telnet, use AAA, restricted management VLAN/VRF and audit logs.

## Official references
- [Cisco IOS](https://www.cisco.com/c/en/us/products/ios-nx-os-software/ios-technologies/index.html)
- [Cisco VLAN trunk configuration](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan-trunks.html)
- [Cisco enable secret command](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/security/d1/sec-d1-cr-book/sec-cr-e1.html)
- [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1Q/10323/)
- [Linux ip-link](https://man7.org/linux/man-pages/man8/ip-link.8.html)
- [Microsoft Set-NetAdapter](https://learn.microsoft.com/en-us/powershell/module/netadapter/set-netadapter)
- [Microsoft Get-NetAdapterAdvancedProperty](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapteradvancedproperty)
- [Wireshark VLAN fields](https://www.wireshark.org/docs/dfref/v/vlan.html)
- [TShark](https://www.wireshark.org/docs/man-pages/tshark.html)
- [RFC 7348 VXLAN](https://www.rfc-editor.org/rfc/rfc7348)
- [RFC 8365 EVPN overlays](https://www.rfc-editor.org/rfc/rfc8365)
- [Scapy documentation](https://scapy.readthedocs.io/en/latest/)
- [Yersinia manual](https://linux.die.net/man/8/yersinia)
