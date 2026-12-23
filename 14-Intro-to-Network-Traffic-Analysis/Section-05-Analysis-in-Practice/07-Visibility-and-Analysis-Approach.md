# Environment, sensor placement and persistence

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Know the environment
Maintain role-aware inventory, diagrams, VLAN/routing boundaries and approved services. DHCP/DNS, authentication, file shares and domain controllers commonly create client-to-infrastructure traffic; client-to-client activity can also be legitimate. Verify exceptions and business ownership rather than relying on a blanket rule.

## Placement and duration
An edge sensor may observe inbound/outbound traffic but miss east-west traffic; host or segment visibility can complement it. Use authorized mirrored traffic, relevant logs and documented capture drop metrics. If low-frequency activity is suspected, request a longer approved observation window or historical flow records; minimize collection and apply retention/privacy policies.

## Triage order
Start with familiar HTTP(S), FTP, email, TCP and UDP; then inspect SSH, RDP or Telnet in light of remote-access policy. Use role, direction, volume and timing to prioritize novel internal flows, changed User-Agent strings or unusual ephemeral/listening services. User-Agent is self-reported; a random port is not automatically hostile. Verify listening state with endpoint telemetry. Internal-origin incidents exist; do not presume an internet origin.

## Optional exercise
Draw a fictional edge, two VLANs and a file server. Mark which observations are visible to each sensor and which require endpoint logs. Explain why a missing packet is not evidence of no traffic. [MITRE application protocols](https://attack.mitre.org/techniques/T1071/) · [Zeek connection records](https://docs.zeek.org/en/current/reference/logs/conn.html)
