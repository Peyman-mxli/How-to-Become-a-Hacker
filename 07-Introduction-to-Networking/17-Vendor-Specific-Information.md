# Section 17 — Vendor Specific Information

Source: learner-supplied HTB Academy Section 17, [official course](https://academy.hackthebox.com/course/preview/introduction-to-networking). Complete independent English explanation with explicit corrections, original examples, safe configuration references and defensive analysis. No mandatory questions; +10 displayed, not confirmed earned.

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

## VLANs and the XQ office example
VLAN (Virtual Local Area Network) is a logical Layer 2 broadcast domain. One managed switch can host multiple independent VLANs across ports; trunks can extend VLANs between switches. Broadcasts are normally forwarded only within that VLAN; communication between different VLANs requires Layer 3 routing (router-on-a-stick, separate router ports, or multilayer switch SVIs). Routing policy is required to restrict inter-VLAN access. A VLAN and IP subnet are different layers; normally assign a unique subnet per VLAN, but Layer 2 VLAN does not inherently require IP or exactly one subnet. Source XQ startup has one switch and router, web/database servers and departments; segment to contain broadcasts and limit unauthorized access.
| Department | VLAN | IPv4 subnet | Illustrative gateway |
|---|---:|---|---|
| Servers | 10 | 192.168.1.0/24 | 192.168.1.1 |
| C-Level | 20 | 192.168.2.0/24 | 192.168.2.1 |
| Finance | 30 | 192.168.3.0/24 | 192.168.3.1 |
| HR | 40 | 192.168.4.0/24 | 192.168.4.1 |
| Marketing | 50 | 192.168.5.0/24 | 192.168.5.1 |
| Support | 60 | 192.168.6.0/24 | 192.168.6.1 |
Benefits: logical organization independent of physical location, broadcast containment, simplified group administration, reduced unnecessary broadcast processing and stronger isolation with access policies. Does not increase physical link speed, prevent every broadcast storm, guarantee confidentiality or stop all insider threats. Switches normally forward known unicast only to selected port; VLAN membership does not expose all traffic. Storm control, STP, ACLs and endpoint/application authentication remain important.
```mermaid
flowchart TD
 R[Router / inter-VLAN ACL] -->|802.1Q trunk| S[Managed switch]
 S --> A[VLAN 10 Servers]
 S --> B[VLAN 20 C-Level]
 S --> C[VLAN 30 Finance]
 S --> D[VLAN 40 HR]
 S --> E[VLAN 50 Marketing]
 S --> F[VLAN 60 Support]
```
VLAN ID 12 bits = 4096 values. VID 0 priority-tagged (not ordinary VLAN membership), VID 4095 reserved; ordinary IDs 1–4094. Cisco traditional normal range 1–1005, VLAN 1 default and generally cannot delete; 1002–1005 reserved legacy FDDI/Token Ring on many platforms. Extended 1006–4094. VLAN persistence depends on platform, IOS release and VTP version/mode; classic normal range often stored in vlan.dat; extended may be in running/startup configuration or supported VTPv3 database. Do not assume extended VLANs cannot be saved. Name, type, state, MTU may be configurable depending platform. VLAN 1 remains present; avoid relying on it for user/native/management traffic where feasible.
### Membership and ports
Static membership: administratively assign access port to VLAN. Dynamic membership historically VMPS (VLAN Membership Policy Server) maps MAC to VLAN; modern 802.1X/RADIUS policy can assign VLAN based on authenticated identity. MAC-only membership can be impersonated; macchanger is a Linux MAC-address utility, legitimate in authorized privacy/testing contexts, not proof of identity. Static assignments reduce some risks but physical port access remains a concern. Dynamic certificate-based admission may provide stronger security than unmanaged static access. No MAC impersonation exercise.
Access port typically carries untagged frames for one data VLAN, with possible separately tagged voice VLAN. Trunk carries multiple VLANs, usually tagged; native VLAN commonly untagged unless configured otherwise. Native VLAN and allowed VLANs must match intended policy at both ends. Routed ports, hybrid modes and platform-specific behavior mean not every port is necessarily access/trunk. A trunk does not route IP between VLANs.
```mermaid
flowchart LR
 P[PC VLAN 10] -->|Untagged access| S1[Switch A]
 S1 -->|802.1Q trunk VLAN 10 and 20| S2[Switch B]
 S2 -->|Untagged access| Q[PC VLAN 10]
 S2 -->|Untagged access| R[PC VLAN 20]
```
Approved isolated simulator example, not executed:
```text
configure terminal
vlan 10
 name SERVERS
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
exit
end
show vlan brief
```
For a deliberately configured inter-switch trunk use switchport mode trunk, explicit allowed VLANs, consistent dedicated native VLAN and switchport nonegotiate where supported; configure both ends with approved change plan. Do not apply blindly to production uplinks. Verification: show interfaces trunk, show interfaces switchport, show spanning-tree vlan 10. Example access policy: Finance may access approved server HTTPS, guest/Support denied direct database port; router ACL/firewall enforces. VLAN tag alone is not authorization.

## IEEE 802.1Q tagging and ISL
ISL (Inter-Switch Link) is obsolete Cisco proprietary encapsulation adding a 26-byte header and 4-byte trailer around original Ethernet frame; 802.1Q is interoperable modern tagging. Ordinary untagged Ethernet frame: destination MAC 6B, source MAC 6B, EtherType/length 2B, payload, FCS 4B. IEEE 802.1Q inserts 4 bytes after source MAC, before original EtherType/length; FCS recomputed. TPID 16 bits commonly 0x8100 for C-tag; other tag types e.g. 0x88a8 service tag. TCI 16 bits: PCP (priority code point) 3 bits, DEI (drop eligible indicator, formerly CFI) 1 bit, VID 12 bits. PCP 0–7 QoS marking, not guaranteed priority; DEI marks potential discard eligibility, not automatic drop. One tag identifies one VID; 4094 possible ordinary IDs, not 4094 VLANs in one frame. 802.1ad provider bridging (Q-in-Q, stacked tags) is legitimate service/customer separation, not synonymous with an attack.
```text
Untagged: [Dst MAC][Src MAC][Type/Length][Payload][FCS]
Tagged:   [Dst MAC][Src MAC][TPID][TCI][Type/Length][Payload][FCS]
TCI:      [PCP 3 bits][DEI 1 bit][VID 12 bits]
```
Original offline worked example PCP=5, DEI=0, VID=20: (5 << 13) | (0 << 12) | 20 = 40980 = 0xA014. TPID + TCI in network byte order: 81 00 A0 14. Decode VID=TCI & 0xFFF; PCP=(TCI>>13)&7; DEI=(TCI>>12)&1. Standard 1500-byte payload Ethernet frame 1518 bytes including FCS, 1522 with one tag, excluding preamble/IFG; captures often omit FCS and NIC offload may remove tag before capture. Stacked tags add more overhead; MTU/support must be checked. Tag insertion and removal happen at configured interfaces, not unconditional behavior on all ports.
## VLAN-capable NICs: Linux and Windows
Linux 802.1Q module can be built-in or loadable. Source uses sudo modprobe 8021q, lsmod | grep 8021, ip a, deprecated sudo vconfig add eth0 20, modern ip link. lsmod only shows loaded modules, not built-ins. Linux parent interface may be eth0 or enp...; VLAN subinterface eth0.20@eth0 indicates link parent. The source assigns 192.168.1.1/24 to VLAN 20, inconsistent with XQ subnet plan (VLAN 20=192.168.2.0/24); independent examples possible, but keep consistent here. Use an unused illustrative host 192.168.2.10/24, not gateway. On owned isolated lab with compatible trunk and authorized change, not ordinary home/work network or HTB unassigned targets:
```bash
sudo modprobe 8021q
lsmod | grep 8021
ip -br address
sudo ip link add link eth0 name eth0.20 type vlan id 20
sudo ip addr add 192.168.2.10/24 dev eth0.20
sudo ip link set dev eth0.20 up
ip -d link show eth0.20
ip -br address show eth0.20
# Cleanup only the lab interface created above:
sudo ip link delete eth0.20
```
ip link add creates virtual device; link selects parent; name labels subinterface; type vlan id sets tag; addr add configures IP; set up enables; -d detailed link metadata; delete removes subinterface. Expected illustrative eth0.20@eth0 UP, vlan protocol 802.1Q id 20, 192.168.2.10/24. Runtime config not necessarily persistent. nmcli (NetworkManager) can manage persistent profiles, vconfig deprecated. WSL2 usually virtual Ethernet, not direct physical trunk; do not run changes blindly, use isolated compatible VM or owned lab.
Windows Device Manager: Network adapters > approved physical Ethernet adapter > Properties > Advanced > VLAN ID (if supported) > value > OK. Driver labels vary; some omit this option; changes can disrupt connectivity. PowerShell inspection:
```powershell
Get-NetAdapter | Format-Table -AutoSize
Get-NetAdapterAdvancedProperty -Name "Ethernet 2" -DisplayName "VLAN ID"
```
Example only, authorized lab adapter with vendor support:
```powershell
Set-NetAdapter -Name "Ethernet 2" -VlanID 10
```
Administrator permission may be required. Record original configuration and restore it using supported method after lab. DisplayName localized/vendor-specific; Name placeholder. Example expected DisplayValue 10, RegistryKeyword may differ. No commands executed or driver compatibility tested.
### Wireshark and TShark
Offline filters vlan, vlan.id == 10, vlan.priority, vlan.dei (field names consult Wireshark reference), cdp, stp, vxlan. Existing authorized capture only:
```bash
tshark -r "example.pcapng" -Y vlan -T fields -e vlan.id | sort -n -u
```
-r reads capture; -Y display filter; -T fields output selected fields; -e vlan.id select VID; sort -n numeric, -u unique. Multiple tags may produce multiple values per row; use -E occurrence=a and split comma-separated values if needed, then sort. Source example IDs 1,2,3,7,10,20,30,40,50,60,70,80,90,121,125,224 are supplied example output, not our result; no capture supplied. Do not infer all network VLANs from capture visibility. Wireshark packet detail expands 802.1Q header to show PCP/DEI/VID. Original mock visual frames replace external screenshots, not actual capture screenshots.

## VLAN security: DTP, double-tagging and defenses
DTP (Dynamic Trunking Protocol) is Cisco trunk negotiation, distinct from VTP VLAN distribution. Misconfigured dynamically negotiating edge ports may form unintended trunks with untrusted devices, permitting traffic across otherwise separate segments. Defaults vary by switch/model/release; do not assume all ports enable DTP. Double-tagging abuse depends on handling of nested tags and native VLANs, ingress admission, topology and egress policy; unintended interpretation of an inner tag can cross an isolation boundary. Often limited to one-way injection, not automatic bidirectional connectivity or access to all traffic. Legitimate Q-in-Q is provider bridging; do not treat every stacked frame as hostile. Yersinia is a historical Layer 2 protocol security testing tool; Scapy is a Python packet manipulation/analysis library; source mentions both for VLAN attacks. No attack commands, crafted frames, spoofing or live attack simulation. Study attack classes and defensive evidence using authorized offline captures. 
```mermaid
flowchart LR
 U[Untrusted edge] --> P[Explicit access policy]
 P --> F[Reject unexpected trunk / tags]
 F --> M[Monitor logs and counters]
```
Mitigations: explicitly configure access ports, disable unnecessary dynamic trunk negotiation (nonegotiate where supported), restrict trunk allowed VLANs, dedicated unused native VLAN not assigned to user ports, tag native VLAN where supported and consistently configured, disable unused ports, 802.1X identity-based admission, BPDU Guard on appropriate edge ports, storm control, management-plane isolation, ACL/firewall between VLANs. Review actual platform behavior; no universal blanket command. CDP/LLDP and trunk status logs help inventory. Static port membership alone is not authentication. Defense in depth; encryption still needed.

## VXLAN — Virtual eXtensible Local Area Network
Traditional VLAN has 12-bit VID and 4094 ordinary IDs; STP blocks redundant Layer 2 paths to prevent loops. Data centers need scalable segmentation across routed fabric, multi-tenant networks and VM mobility. RFC 7348 VXLAN provides Layer 2 overlay over Layer 3 IP underlay. VTEP (VXLAN Tunnel Endpoint) encapsulates inner Ethernet frames in VXLAN (8-byte header), UDP (default destination 4789), outer IP and Ethernet; remote VTEP decapsulates. VNI 24 bits = 2^24 = 16,777,216 theoretical values (usable range depends on reservations/platform). Example VLAN 10 mapped to VNI 10010 by configuration, not automatic. Underlay routes outer IP using ECMP where supported; overlay bridges within VNI. EVPN (BGP Ethernet VPN, RFC 8365 for network virtualization overlays) can distribute MAC/IP reachability rather than rely only on flood-and-learn. VXLAN does not eliminate STP everywhere, inherently encrypt, authenticate or guarantee tenant isolation; correct VNI mappings, control-plane policy, underlay security, segmentation and optional cryptographic protection are necessary. Routing between VNIs is possible through authorized gateways.
```mermaid
flowchart LR
 A[VM A VNI 10010] --> T1[VTEP A]
 T1 ==>|UDP 4789 over routed fabric| T2[VTEP B]
 T2 --> B[VM B VNI 10010]
```
Packet: [Outer Ethernet][Outer IP][UDP][VXLAN 8B][Inner Ethernet frame]. Typical IPv4 untagged outer headers add 50 bytes relative to inner Ethernet frame excluding FCS (14+20+8+8); outer IPv6 adds 70 bytes, VLAN tags/options may add more. Ensure MTU for encapsulation. Example 1514-byte inner frame plus 50 = 1564 bytes excluding outer FCS; outer IP packet 1550. No live overlay deployment.
## CDP and STP traffic interpretation
CDP Cisco Discovery Protocol operates at Layer 2, discovers directly connected neighbors. CDPv2 advertisements commonly include device ID, address TLV, port ID, capability, software version and platform. Source example CDPv2 TTL 180s (advertisement hold time, not IP TTL), checksum marked incorrect, length 180; identifies a router, Ethernet0/0, C880 IOS software, Cisco 881 hardware. Host/IP redacted in public notes; checksum error may reflect capture/implementation issue, not proof of attack. TLV = type-length-value. CDP not authenticated device identity proof. Disable on untrusted/unnecessary interfaces where appropriate (no cdp enable on supported IOS interface; no cdp run globally only if approved); LLDP is IEEE 802.1AB alternative, similar disclosure risks. CDP/LLDP are not routing protocols.
STP prevents loops in bridged network by electing root bridge and selecting loop-free forwarding topology. RSTP (historically IEEE 802.1w, incorporated into later standards) improves convergence. BPDU Bridge Protocol Data Unit advertises root ID, bridge ID, path cost, port ID and timers. Lowest bridge ID wins root election; priority and extended system ID plus MAC contribute. Source example RSTP flags Learn/Forward, bridge-id 8001..., root-id 8001.AA..., cost 0, port-id 8001, message-age 0, max-age 20s, hello 2s, forward-delay 15s. These are supplied example values, not captured here; root path cost 0 normally indicates root advertisement, but differing IDs or malformed synthetic examples require caution. RSTP does not simply wait legacy timers at every transition. Root guard and BPDU guard have different roles; do not disable STP to improve bandwidth. 
```mermaid
flowchart TD
 R[Root switch] --> A[Switch A]
 R --> B[Switch B]
 A -. Redundant nonforwarding path .- B
```
CDP and STP both Layer 2 but discovery vs loop prevention. Offline Wireshark cdp and stp filters. Free Wireshark/TShark, iproute2, NetworkManager; Cisco Packet Tracer free with eligible account/course, proprietary not open-source; use official Cisco training portal, no install needed. Open-source alternatives Linux bridge/VLAN namespaces or FRRouting for routing concepts; not exact IOS emulation.
## Project applications
UniTrack conceptual VLAN 10 servers, 20 administrators, 30 QR scanners, 40 student/guest with distinct prefixes, management VLAN/VRF and explicit ACLs. QR API HTTPS accessible only as required; private database accepts backend only; student VLAN cannot directly reach admin management. ProTrack-MX cloud isolation and Supabase RLS protect different layers; VLAN does not replace RLS. No existing projects modified. 

## Visual resources
![Original Section 17 atlas](Assets/17-Vendor-Specific-Information-Visual-Atlas.svg)
[View atlas](Assets/17-Vendor-Specific-Information-Visual-Atlas.svg) — ten panels. [Offline companion](Assets/17-Vendor-Specific-Information-Interactive.html) — VLAN frame TCI calculator, broadcast domain model and VLAN/VXLAN capacity comparison. Original visual recreations, not pixel-identical chat or source screenshots. Download HTML and open locally; no traffic generated.
## Technical guides
- [66 Cisco IOS management](Tools/66-Cisco-IOS-Management.md)
- [67 VLANs and 802.1Q](Tools/67-VLAN-8021Q.md)
- [68 VLAN interfaces and packet analysis](Tools/68-VLAN-NIC-Wireshark.md)
- [69 VLAN hardening](Tools/69-VLAN-Hardening.md)
- [70 VXLAN, CDP and STP](Tools/70-VXLAN-CDP-STP.md)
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

## Checkpoint
All supplied topics covered; no mandatory questions or exercise. No commands run on user's devices, installation, packet capture, attack or configuration changes. Await Mark Complete & Next and Section 18.
