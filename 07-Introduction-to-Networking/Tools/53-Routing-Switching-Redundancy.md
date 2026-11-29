# Routing Switching Redundancy

| Term | Full name | Function | Identifier | Defense | Example |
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

## Practical context

VLAN is segmentation, 802.1Q is tagging, VTP distributes VLAN definitions, STP resolves loops. CDP and LLDP advertise local neighbors. IGRP legacy; RIP hop count; OSPF SPF cost; EIGRP DUAL. HSRP/VRRP share virtual gateway identity and select active forwarding router. Example two routers share 192.0.2.1 virtual gateway; backup can take over; no guarantee zero interruption. FRRouting https://docs.frrouting.org/ supports routing protocols including OSPF/RIP and VRRP. On approved configured system vtysh -c 'show ip route' reads route state; -c executes one command. Optional Ubuntu frr package can start services; no install. Wireshark offline filters vlan, stp, cdp, ospf, rip, vrrp, hsrp, eigrp. Check VLAN membership, permitted trunks, root placement, adjacency and route policy; restrict control-plane access. UniTrack conceptual segmentation only.

## References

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
