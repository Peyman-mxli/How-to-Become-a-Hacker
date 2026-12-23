# Passive capture, SPAN, TAP and wireless visibility

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

A normal switched port receives traffic addressed to it plus relevant flooded/broadcast/multicast frames. Promiscuous mode allows a NIC to accept more of the traffic delivered to it; it does not instruct the switch to mirror unrelated unicast. Passive monitoring receives a duplicate via a switch SPAN/mirror session, a monitor output on a TAP, an approved virtual-switch mirror or host-local observation.

| Method | Placement | Limit |
|---|---|---|
| Local capture | Endpoint/vNIC | Only visible local traffic |
| SPAN | Switch source port or VLAN to destination | Oversubscription, platform restrictions, duplicate copies |
| TAP monitor output | In-line physical link, analysis off path | Link-only perspective, aggregation capacity |
| Flow export | Router/firewall telemetry | No full payload; sampling and timing matter |

### Configuration planning

Do not configure production switches without permission and a rollback plan. In an authorized lab, select a documented source interface and direction (RX, TX or both), a dedicated analysis destination of adequate aggregate capacity, and validate source and destination counters. Exact commands depend on hardware and software; Cisco's guide is linked below. Avoid plugging monitor output back into production. Secure sensor management through a separate approved path.

Wi-Fi managed-mode capture is not equivalent to radio monitor mode. Association to an SSID does not grant access to every station's data. Monitor mode depends on adapter/driver/channel/OS; encrypted frames may remain unreadable and enabling it can interrupt ordinary connectivity. WSL2 sees its virtualized network, not automatically all Windows traffic.

### Optional exercise

Use the offline architecture diagram and compare two 700 Mb/s directions mirrored to one 1 Gb/s monitor. At least 400 Mb/s of offered rate exceeds that output capacity under simultaneous peaks, before accounting for other overheads. Document what such gaps mean for incident claims.

### Troubleshooting

Check interface selection, direction, link speed, capture counters and known traffic; investigate VLAN handling and duplicate mirrors. Do not conclude a missing flow never occurred.

References: [Cisco SPAN](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/mgmt/management-configuration-guide/span.pdf), [Wireshark capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html).
