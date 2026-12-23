# Network infrastructure security

[Classroom](README.md)

A network connects assets at layers: switching (local frames/VLANs), routing (IP forwarding), transport (TCP/UDP), application services and security policy. Routers route across networks, switches forward within layer-2 domains, firewalls filter relationships, and endpoints implement service and identity policy. A port is a transport identifier, not a guarantee of a particular service or vulnerability.

## Assessment questions
| Control | Approved evidence | Limits |
|---|---|---|
| Asset inventory | Owner-provided device, firmware and service list | Inventory can be stale |
| Service exposure | Scoped, authorized observation or synthetic packet evidence | Open service is not a weakness by itself |
| Network segmentation | Intended and sanitized observed flow matrices | One flow does not prove all routes |
| Protocol security | Approved configuration or supplied synthetic capture | Capture vantage and encryption affect visibility |
| Firmware/patch status | Build and applicable vendor advisory | Version banners and backports may differ |
| Administrative access | Sanitized role/config policy | No actual passwords in report |

Reconnaissance identifies context; port scanning is active discovery, and service enumeration attributes a protocol/service to the endpoint. Never scan a new address because a map lists it. TCP/UDP behavior differs; absence of response can reflect filtering or missing observation. Lateral movement denotes crossing or expanding access across trust boundaries; conceptual impact analysis is enough for this lesson.

Fictional permitted flow example: employee zone -> application server HTTPS allowed; guest zone -> administration service denied. A documented expected deny with no observation is unmeasured, not passed. A simulated mismatch merits a review of intended firewalls, routing and endpoint authorization.

Free tools: Wireshark, tcpdump and Nmap (in authorized lab contexts only); current lesson requires none. See the offline tool for policy comparison without touching a network. Reference [NIST 800-115](https://csrc.nist.gov/pubs/sp/800/115/final).
