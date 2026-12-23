# Section 01 — Network Traffic Analysis

[Module index](README.md) | [Expanded classroom](Section-01-Network-Traffic-Analysis/README.md) | [Portfolio](../README.md)

## Learning objectives

Define NTA; distinguish baselines from detections; identify network-layer evidence; choose a capture point and analyzer; distinguish capture from display filters; follow an evidence-driven investigation through remediation and monitoring.

## Prerequisites and scope

Knowledge of Ethernet, IP addressing, switching/routing, TCP/UDP, DNS and HTTP from Module 07 is useful. Use only traffic you own or have written authorization to collect. The exercises in this lesson use a synthetic, offline capture, not actual student, production, household or HTB target traffic. No paid tool or hardware is needed.

## Why analyze traffic?

NTA is the systematic examination of observed communications to characterize normal service and protocol use, understand reliability, investigate suspicious activity and support incident response. It may help meet evidence and monitoring controls but does not by itself demonstrate compliance. Legitimate accounts and permitted administration tools can be abused; endpoint and application logs are therefore essential context.

| Objective | Evidence | Example |
|---|---|---|
| Collect current communications | Time-bounded packet capture or flow records | Identify recurrent service failures |
| Establish normal behavior | Time-of-day, asset role, peers, port/protocol mix and byte volume | Compare weekday app-server traffic to its historical range |
| Investigate protocol problems | TCP retransmissions/resets, DNS errors, HTTP response codes when observable | Distinguish a failed handshake from a server-side error |
| Identify possible malicious activity | Unexpected peer/service, unusual volume, suspicious sequence | Correlate a surge in SYN-only attempts with authorized scanning schedule |
| Hunt or review incidents | Retained capture, flow, identity and host evidence | Reconstruct which approved service was contacted during an incident |

Network evidence is incomplete: encryption, asymmetric routing, capture loss and placement all change what an analyst can observe. Do not claim malware, exploitation or unauthorized access solely from a port or a single abnormal packet.

## Baseline and SYN example

Record normal peer pairs and destination services by asset role, working hour and day; calculate rates and distributions using comparable windows. Annotate approved deployments and vulnerability scans. For illustration, an application server normally communicates over HTTPS with a known proxy and database traffic with its designated database. A sudden burst of connections to many seldom-used destination ports merits investigation; an approved inventory scan may explain it.

TCP commonly opens a connection with SYN, SYN-ACK and ACK. A concentration of initial SYNs to distinct ports with few completed handshakes can be a scan-like pattern. Retransmission, unreachable service, packet-loss and monitoring direction are alternative explanations; compare distinct ports, time window, completion rate and supporting logs. Never generate a scan against an external host for this lesson.

## Required knowledge

| Topic | Analyst's interpretation |
|---|---|
| TCP/IP and OSI | Map application, transport, network and link evidence; use layer-specific troubleshooting |
| Switching and routing | A switch learns MAC addresses; known unicast generally goes to the relevant port. A router forwards between IP networks |
| Ports and protocols | A port is a transport endpoint; port numbers suggest but do not prove application identity. ICMP and ARP lack TCP/UDP ports |
| IP packets and transport | Inspect source/destination, length, TTL/hop limit, transport ports, sequence/acknowledgment and flags |
| Encapsulation | Recognize headers and possible VLAN tags, tunnels or encryption before making assumptions |

TCP provides a reliable ordered byte stream, not application-message boundaries. UDP carries independent datagrams; delivery, order and retransmission are not guaranteed by UDP. Applications can implement those features themselves. Packet capture reconstruction also depends on packet availability, regardless of transport.

Application data -> transport segment/datagram -> IP packet -> link-layer frame (Ethernet may include a tag and a trailer on the wire). Some adapters omit FCS; tunnels may add additional protocol layers. See [protocol chapter](Section-01-Network-Traffic-Analysis/02-Protocols-and-Encapsulation.md).

## Capture environment and equipment

| Tool or mechanism | Role | Free-first learning choice |
|---|---|---|
| tcpdump | libpcap-based capture and packet summary | Offline PCAP on Linux |
| TShark | Terminal Wireshark dissectors and field extraction | Offline PCAP/PCAPNG |
| Wireshark | Graphical packet inspection, statistics and stream views | Open synthetic PCAP |
| ngrep | Regex matching against available packet payload | Offline cleartext fixture; not a TLS decoder |
| tcpick | Legacy TCP connection tracking/reassembly | Optional offline comparison; prefer maintained Wireshark |
| Network TAP | Copy traffic observed on its attached physical link | Conceptual diagram only; no purchase |
| SPAN/port mirroring | Switch-generated copy of configured sources/directions | Conceptual diagram only; no production changes |
| Elastic Stack | Ingest structured events, index and visualize | Free self-managed Basic features only; optional |
| SIEM, including Splunk | Correlate events and investigate; paid features vary | Local CSV/JSON analysis, no paid plan |

A backbone link may carry aggregated traffic whereas a workstation access link observes only a small part of the network. Same VLAN membership is not sufficient to observe all other unicast communications on a switched network. Promiscuous mode cannot compel a switch to deliver other ports' traffic. TAP and SPAN copies are constrained to selected links, source directions and hardware capacities; oversubscription can lose mirrored packets. Capture on a Windows native interface for Windows-side visibility; WSL2 often uses a NAT virtual network, not the full physical LAN.

## Berkeley Packet Filter (BPF)

In packet capture tooling, the libpcap expression is compiled into a filter program that selects packets. Classic BPF is distinct from broader modern Linux eBPF; BPF filtering is not a full payload/protocol dissector. Use quotes so the shell passes the complete expression as one argument.

| Capture expression | Meaning |
|---|---|
| `tcp` | TCP packets |
| `udp` | UDP packets |
| `port 53` | Either endpoint on port 53 for supported port-bearing transports |
| `tcp port 443` | TCP source or destination port 443 |
| `host 192.0.2.10` | Either endpoint matches the documentation address |
| `src host 192.0.2.10 and tcp dst port 443` | Specific source and TCP destination port |
| `tcp and not port 443` | TCP except either endpoint port 443 |

Wireshark display filters such as `tcp.port == 443` select what is displayed rather than deciding what to retain at capture time. In tcpdump `-r` reads an existing file and an appended BPF expression selects printed packets; in TShark `-Y` is a display filter and `-f` is a capture filter.

## NTA workflow

1. Ingest: define question, scope, approved vantage point, time and storage. Acquire evidence, note dropped packets and keep a protected original.
2. Reduce noise: use reversible display filtering first when reasonable. Capture filters permanently exclude unmatched traffic from that file; broadcast/multicast may itself be relevant (ARP, DHCP, DNS discovery).
3. Analyze and explore: examine host pairs, protocols, flags, sequence and timing. Is encryption expected? Is a resource access authorized (verify identity/application logs)? Is a peer relationship unusual?
4. Detect and alert: assess errors, availability, benign versus potentially malicious explanations and confidence. IDS may alert using signatures or behavioral logic; IPS can block traffic inline if properly configured. Do not equate an alert with proof.
5. Fix and monitor: authorize a corrective change; compare equivalent pre/post windows, service health and false positives. Revisit acquisition and filtering as needed. The course depicts four analysis stages and treats this fifth stage as follow-up; real investigations iterate.

## Original visual atlas

![Eight conceptual panels for NTA](Section-01-Network-Traffic-Analysis/nta-atlas.svg)

[Offline interactive classroom](Section-01-Network-Traffic-Analysis/interactive.html) — baseline comparison, visibility and filter reasoning using synthetic data.

## Optional practice

Follow the expanded [offline lab](Section-01-Network-Traffic-Analysis/07-Offline-Lab.md) for a synthetic packet capture, or the [command reference](Section-01-Network-Traffic-Analysis/Command-Reference.md). Examples never require a live target. Do not confuse documentation with completed practice.

## Project applications

For UniTrack or ProTrack-MX, define expected HTTPS and database peer relationships, correlate sanitized proxy/application logs and error rates, and investigate anomalous destination services. Do not collect student identifiers, session cookies or database credentials. No vulnerability or existing configuration is asserted. Use staging-only fixture evidence.

## References

- [Wireshark capture filters](https://wiki.wireshark.org/CaptureFilters), [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html), [display-filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html).
- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html), [pcap-filter manual](https://manpages.ubuntu.com/manpages/bionic/man7/pcap-filter.7.html).
- [IANA port registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml); [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293); [UDP RFC 768](https://www.rfc-editor.org/rfc/rfc768).
- [Cisco SPAN](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/mgmt/management-configuration-guide/span.pdf), [Microsoft WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking).
- [ngrep upstream](https://github.com/jpr5/ngrep), [tcpick Ubuntu package](https://packages.ubuntu.com/noble/tcpick), [Elastic subscriptions](https://www.elastic.co/subscriptions), [Splunk Free](https://help.splunk.com/en/data-management/splunk-enterprise-admin-manual/10.6/configure-splunk-licenses/about-splunk-free).
- Source scope: learner-supplied Section 1 on December 22, 2026. Independent explanation, not a reproduction; [HTB source workflow illustration](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/81/workflow.png) linked for attribution.

## Questions and Answers

No mandatory assessment question or graded practical appears in the complete supplied Section 1. Optional exercises are separate. HTB completion and earned XP require learner evidence; no XP amount was supplied.
