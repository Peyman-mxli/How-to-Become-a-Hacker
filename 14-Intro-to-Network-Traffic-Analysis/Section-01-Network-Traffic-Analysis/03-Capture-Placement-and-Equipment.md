# Capture placement, TAPs and SPAN

[Class index](README.md)

## Vantage points

A workstation interface typically sees its own transmitted/received traffic plus relevant broadcast and multicast. A trunk or backbone may contain many VLANs or aggregated flows. A routed link may show changed link-layer addresses, NAT or encapsulation. Capturing on an authorized local endpoint does not automatically grant visibility on the rest of the network.

| Mechanism | Placement | Trade-off |
|---|---|---|
| Endpoint | Host interface or loopback | Useful local context, restricted network visibility |
| Network TAP | Physical link with monitor outputs | Copies traffic on that link; installation may require planned downtime and capacity |
| SPAN | Switch configured to mirror selected ports/VLANs/directions | Flexible, but monitoring port may oversubscribe or omit device-specific traffic |
| Flow exporter | Router, switch, host or sensor | Lower storage cost; generally no full payload |

A passive optical or copper TAP typically provides a copy through monitor interfaces; powered/aggregation designs vary. It is not accurate to say a passive TAP necessarily receives a frame then reinjects it. Understand hardware-specific fail-open behavior and bidirectional aggregation. Vendor examples in source: [Gigamon](https://www.gigamon.com/) and [Niagara Networks](https://www.niagaranetworks.com/products/network-tap). No equipment procurement is required.

SPAN configuration planning (not device commands): identify source interface/VLAN; select ingress/egress/both, confirm destination speed and isolation, check platform constraints, obtain change approval, test a known authorized flow, inspect drops, record configuration and restore changes through approved rollback. Monitoring 1 Gbit/s of input and 1 Gbit/s of output through a 1 Gbit/s mirror can lose packets when both directions burst. Capture drop counters do not reveal every upstream mirror loss.

## Windows 11 and WSL2

Use Wireshark on native Windows to inspect an approved Windows interface. WSL Ubuntu normally has guest-side virtual interfaces under NAT; mirrored mode changes architecture but does not promise physical LAN visibility. Use `ip -brief address` (one line per interface with addresses), `ip route show` (guest routes), or PowerShell `Get-NetAdapter` (Windows adapter inventory). These are read-only; do not change the user's networking mode.

Optional exercise: inspect an offline capture instead; write which interface could plausibly observe a fictional DNS exchange between two clients and what it cannot see. Validate by comparing the conceptual diagram or the visibility view. No network configuration changes.

References: [Cisco SPAN guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/mgmt/management-configuration-guide/span.pdf), [WSL network documentation](https://learn.microsoft.com/en-us/windows/wsl/networking), [Wireshark capture setup](https://wiki.wireshark.org/CaptureSetup).
