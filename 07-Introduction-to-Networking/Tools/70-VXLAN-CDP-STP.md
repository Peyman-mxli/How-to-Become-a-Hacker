# VXLAN, CDP and STP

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
