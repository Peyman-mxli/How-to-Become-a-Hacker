# Type 5 of 5 — Network virtualization

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## Definition
Network virtualization creates logical interfaces, switches, segments, routers or network functions over underlying physical connectivity. Virtual switches forward frames; virtual NICs connect guests; VLANs segment layer-2 traffic; overlays may carry logical networks across physical networks; SDN separates logical control from forwarding; NFV implements network functions in software. NAT translates addresses; it is not a firewall guarantee. A VPN provides authenticated private connectivity but is not identical to network virtualization.

## Mechanism
Guest application → TCP/IP stack → virtual NIC → virtual switch/NAT/router → permitted destination. Network mode determines which endpoints can communicate. Physical link capacity remains shared. Firewall policy, route tables, DNS and DHCP have independent roles.

## Setup and mode selection
Use an existing compatible VirtualBox or Hyper-V environment. With VM powered off, inspect Network settings. VirtualBox disconnected mode is strongest for an offline exercise; Internal Network connects VMs with same named segment without ordinary host/LAN access; Host-only connects host and guests, not external network by default; NAT typically provides outbound connectivity, inbound requires configuration; NAT Network can share a NAT segment among guests; Bridged places VM on physical LAN and requires approval. Do not bridge to a corporate or home network merely to practice.

## Optional isolated lab
With two disposable Linux VMs already available, select the same new Internal Network name (e.g. training-private), no other adapter. Use guest network settings to assign 192.0.2.10/24 and 192.0.2.11/24 (documentation range used only in isolated lab), no gateway or DNS. Do not set static addresses on host or real LAN. From first guest:
```bash
ip -br addr
ip route
ping -c 2 192.0.2.11
```

ip shows local interfaces/routes; ping sends two ICMP echo requests only to the other owned training guest. Expected replies if both powered on and policy permits; failure can indicate network name, IP/prefix or firewall. Do not disable firewall to force success. Restore original guest adapter settings after exercise or discard only training VMs. If hardware resources are limited, use the existing offline learning diagram instead.

## Uses and limitations
Private lab segments, separation between application/database tiers, cloud VPCs, virtual firewall policies. Host-only and internal networking are not proof of perfect isolation; guest may have other adapters or shared integration. Keep management interfaces private. Don't expose ports or scan unrelated hosts.

## Review
Which mode reaches host by design? Host-only. Which connects guests without normal host access? Internal. Does NAT imply inbound accessibility? Not by default, but forwarding and configuration change behavior.

## Official references
- [Oracle virtual networking](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/networkingdetails.html)
- [Oracle security guide](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Security.html)
- [IBM virtualization overview](https://www.ibm.com/think/topics/virtualization)
