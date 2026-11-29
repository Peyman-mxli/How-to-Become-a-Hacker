# VLAN hardening and isolation risks

## VLAN security: DTP, double-tagging and defenses
DTP (Dynamic Trunking Protocol) is Cisco trunk negotiation, distinct from VTP VLAN distribution. Misconfigured dynamically negotiating edge ports may form unintended trunks with untrusted devices, permitting traffic across otherwise separate segments. Defaults vary by switch/model/release; do not assume all ports enable DTP. Double-tagging abuse depends on handling of nested tags and native VLANs, ingress admission, topology and egress policy; unintended interpretation of an inner tag can cross an isolation boundary. Often limited to one-way injection, not automatic bidirectional connectivity or access to all traffic. Legitimate Q-in-Q is provider bridging; do not treat every stacked frame as hostile. Yersinia is a historical Layer 2 protocol security testing tool; Scapy is a Python packet manipulation/analysis library; source mentions both for VLAN attacks. No attack commands, crafted frames, spoofing or live attack simulation. Study attack classes and defensive evidence using authorized offline captures. 
```mermaid
flowchart LR
 U[Untrusted edge] --> P[Explicit access policy]
 P --> F[Reject unexpected trunk / tags]
 F --> M[Monitor logs and counters]
```
Mitigations: explicitly configure access ports, disable unnecessary dynamic trunk negotiation (nonegotiate where supported), restrict trunk allowed VLANs, dedicated unused native VLAN not assigned to user ports, tag native VLAN where supported and consistently configured, disable unused ports, 802.1X identity-based admission, BPDU Guard on appropriate edge ports, storm control, management-plane isolation, ACL/firewall between VLANs. Review actual platform behavior; no universal blanket command. CDP/LLDP and trunk status logs help inventory. Static port membership alone is not authentication. Defense in depth; encryption still needed.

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
