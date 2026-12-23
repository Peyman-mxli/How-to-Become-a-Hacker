# Inline placement, network TAPs and resilient architecture

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

Distinguish link placement from active enforcement. A TAP can copy a physical link to receive-only monitoring outputs while the analysis tool is passive. A forwarding IPS or transparent bridge carries production traffic through its forwarding path; policies can permit or block traffic. An inline forwarding sensor typically uses at least two data interfaces (or logical forwarding interfaces) and a management plane. A router or L3 boundary is a useful observation point, not universally the best: traffic switched entirely within a VLAN or communicated within a host may bypass it.

| Decision | Considerations |
|---|---|
| East-west visibility | VLAN/virtual-switch segments, distributed sensors |
| North-south visibility | Internet edge or inter-VLAN routing |
| Failure behavior | Fail-open versus fail-closed, bypass and availability |
| Capacity | Aggregate directions, packets per second, burst and latency |
| Privacy | Minimize scope, protect unencrypted traffic |

### Implementation checklist (planning only)

Map both forwarding directions and redundant paths. Obtain approval and maintenance window for topology changes. Verify link media, speeds, VLAN handling, MTU, latency and rollback. Deploy an observation-only design first when possible. For an inline IPS, validate supported failover/bypass behavior and enforcement rules in an isolated lab; never assume a device will pass traffic on power failure. Separate data and management access. Capture baseline before and after any approved change.

### Optional exercise

Use the classroom placement selector: choose the link for a same-VLAN client-to-client case and for traffic between two VLANs. Explain why a perimeter-only tap will miss both local east-west sessions and internally routed flows that never reach the edge.

### Troubleshooting

If only one direction appears, inspect routing asymmetry and mirror selection. If introducing inline monitoring changes latency or link stability, invoke the approved rollback rather than changing random controls.

Reference: [NIST SP 800-94 sensor placement](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf).
