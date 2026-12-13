# ZTNA, WireGuard and three provider architectures

[Lesson](../10-Network-Security.md)

## Network foundations
An underlay is the physical/IP network carrying packets; an overlay is the logical network over it. A tunnel encapsulates traffic, encryption protects content in transit, authentication verifies identity and policy decides permitted paths. WireGuard uses public-key identities and encrypted UDP transport; management products add enrollment, key distribution, routes, policy and NAT traversal. NAT translates addresses; STUN helps discover externally mapped endpoints; signaling coordinates peer connectivity; relay forwards encrypted traffic when direct paths fail. A relay may see connection metadata but does not inherently decrypt WireGuard payloads. MTU is maximum transmission unit; excessive encapsulation overhead can cause fragmentation or dropped packets.

## Three products independently
| Product | Components | Setup and example |
|---|---|---|
| NetBird | Management, signal, client, WireGuard and relay | Official signed Linux package or Windows installer; cloud or supported self-hosted control plane. Fictional developer workstation accesses private repository only. |
| Tailscale | Coordination, WireGuard clients, DERP/peer relay, policy | Official OS client and identity sign-in; configure reviewed grants/policies. Fictional employee reaches assigned dashboard only. |
| Twingate | Controller, Client, Connector and Relay | Approved connector in private network, authorized user client, resource and group policy. Fictional app team reaches assigned database only. |

No account needed for conceptual study. For actual deployment consult official platform instructions and licensing; do not install multiple competing overlay clients on existing WSL/Windows simply to compare. Self-hosting adds maintenance and infrastructure cost, even if software is free. Product pricing, exact free limits and all feature availability not independently audited. Manual approval in current NetBird is a paid/enterprise feature.

## Optional lab A — policy matrix on paper
Fictional groups: AdminWorkstation, Developer, PrivateServer. AdminWorkstation may reach PrivateServer TCP 22, Developer may reach approved application TCP 443, everything else denied. Document owner, device identity, authentication, rule direction and expected results. Model negative cases: Developer to SSH denied, unauthorized device to app denied. This is a design, not actual deployed rules. Separate host firewall and application authentication from overlay policy.

## Optional lab B — existing environment inventory
```bash
ip -br addr
ip route show
ss -lnt
```

ip -br addr displays interface/address summary; route show displays IPv4 routes; ss -lnt lists listening TCP sockets numerically. Output depends on WSL or host environment; it is not proof of remote reachability. Do not publish real IP addresses or add routes. Existing HTB VPN and Docker may overlap with overlay address ranges or DNS; inspect before any authorized changes.
## Review
Does tunnel encryption grant resource access? No. Does a mesh guarantee direct paths? No. Is a relay necessarily able to read encrypted application traffic? No. Why inspect default policies? Enrollment can create broader access than intended. No practical execution.
## References — checked December 13, 2026
- [NetBird architecture](https://docs.netbird.io/about-netbird/how-netbird-works)
- [Linux installation](https://docs.netbird.io/get-started/install/linux), [CLI](https://docs.netbird.io/get-started/cli)
- [Setup keys](https://docs.netbird.io/manage/peers/register-machines-using-setup-keys), [bootstrap](https://docs.netbird.io/manage/peers/bootstrap-via-config-file), [peer approval](https://docs.netbird.io/manage/peers/approve-peers)
- [Access policies](https://docs.netbird.io/manage/access-control/manage-network-access), [Zero Trust](https://docs.netbird.io/use-cases/security/implement-zero-trust), [ports and firewalls](https://docs.netbird.io/about-netbird/ports-and-firewalls)
- [Tailscale control/data planes](https://tailscale.com/docs/concepts/control-data-planes), [access control](https://tailscale.com/docs/features/access-control)
- [Twingate architecture](https://www.twingate.com/docs/architecture), [connection flow](https://www.twingate.com/docs/client-connection-flow)
- [Ubuntu firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/), [Ubuntu SSH socket activation](https://discourse.ubuntu.com/t/sshd-now-uses-socket-based-activation-ubuntu-22-10-and-later/30189), [OpenSSH server options](https://man.openbsd.org/sshd_config)
