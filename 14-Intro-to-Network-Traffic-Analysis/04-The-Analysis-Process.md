# Section 04 — The Analysis Process

[Module index](README.md) | [Expanded classroom](Section-04-The-Analysis-Process/README.md) | [Section 03](03-Networking-Primer-Layers-5-7.md)

## Objectives

Design a repeatable, authorized analysis procedure; distinguish passive acquisition from inline forwarding; anticipate sensor coverage and capacity; use contextual network baselines and top talkers; identify deviations without overstating what a capture proves. Network analysis supports both troubleshooting and security. No mandatory graded exercise or assessment question appears in the supplied Section 4. The section displays 20 available XP, not independently verified earned.

## From raw traffic to an actionable incident

1. Establish an approved purpose, time range, location and assets. Record the operational issue and competing hypotheses.
2. Acquire at a location that actually sees the relevant traffic. Record clock, direction, filters, snapshot length and drops.
3. Preserve the authoritative capture and derive a working view. Do not treat excluded traffic as nonexistent.
4. Examine endpoint pairs, protocol context, time series, retransmissions, latency and volumes. Compare with a representative baseline.
5. Correlate with inventory, approved changes, firewall, authentication and host logs. Separate direct observation from inference.
6. Escalate according to policy. Re-measure after an authorized correction; keep evidence and update the baseline when appropriate.

## Capture dependencies

| Dependency | Passive observation | Inline forwarding |
|---|---|---|
| Written permission and retention controls | Required | Required |
| Traffic delivery | Mirror/TAP output, virtual mirror or host-local traffic | Packets traverse monitored link/device |
| Capture software or collector | Required | Required |
| Physical topology change | Often unnecessary with existing mirror | May be needed; approved change and rollback |
| Interfaces | Collector input and management as needed | Forwarding device normally has two data paths; TAP output can feed a separate passive sensor |
| Storage/processing capacity | Required | Required; forwarding availability also matters |
| Representative baseline | Strongly recommended | Strongly recommended |

A TAP inserted into a physical link does not necessarily inspect or modify the forwarded traffic itself. A downstream analyzer can be a passive receiver even when the TAP is in-line. Do not conflate the physical position with IPS enforcement. A routed boundary may see traffic between segments, but not communications remaining within a switched VLAN or bypassing that boundary. Promiscuous mode only accepts traffic reaching the NIC. Managed-mode wireless association alone does not reveal all clients' traffic; monitor mode depends on hardware and channel and may capture encrypted frames without decrypting them. WSL2 has a virtualized network perspective.

## Capture tools and workloads

tcpdump and TShark enable terminal inspection; Wireshark offers Capture File Properties, Endpoints, Conversations, Protocol Hierarchy and graphs. NetworkMiner is an additional forensic option, not a requirement. A capture filter (libpcap BPF) excludes packets during capture; a display filter limits the visible subset without removing stored bytes. Use offline copies where possible, avoid root GUI sessions, and do not expose private capture data publicly.

A 100 Mb/s average over ten minutes represents approximately 7.5 GB of wire-rate bytes. File size is not exact because of headers, captured-length limits, traffic overhead and missing packets. Sustained throughput is not the only constraint: packets per second, burst handling, aggregate duplex traffic, memory, disk writes and dissection cost matter. An oversubscribed SPAN destination can drop copied frames while forwarding production traffic normally. Record reported loss, but absence of reported drops does not prove complete visibility.

## Building and using a baseline

Collect multiple comparable windows across normal workdays, off-hours, maintenance and known high-volume activities. Establish roles (client, service, resolver, backup server), directional service relationships, normal volumes and time distributions. Keep provenance, review and update approved changes without automatically declaring new connections malicious. Track sources, destinations, ports, bytes, packets, errors, durations and connection frequency. Account for sensor movement, NAT, encrypted payload, asymmetry and sampling. Remove irrelevant packets from a working view rather than erasing the original or permanently trusting an entire address range.

### Original fictional example

A support team investigates application delay and unexplained files. An authorized collector observes an illustrative 60-second comparison window:

| Relationship | Reference bytes | Observed bytes | Interpretation |
|---|---:|---:|---|
| Workstation A to application server TCP/443 | 120000 | 150000 | Familiar flow, minor increase |
| Workstation B to file server TCP/445 | 30000 | 33000 | Expected role relationship |
| App server to backup target TCP/443 | 200000 | 900000 | 4.5x increase; check scheduled backup |
| Workstation A to workstation B TCP/445 | Not present | 12000 | New peer relationship; review permission and process |
| Workstation B to workstation C TCP/8080 | Not present | 8000 | New peer relationship; investigate expected service |

These are intentionally artificial aggregate observations; no actual capture, successful authentication, file creation, malware or attack is established. The high-volume backup is not automatically the greatest risk. A 445/TCP relationship between clients may be normal in some environments; verify policy, ownership and logs. Port 8080 does not guarantee HTTP. Unauthorized external remote communication over RDP, SSH or Telnet deserves context-aware review, not automatic guilt.

## Automation and manual validation

Use IDS signatures and behavior rules to prioritize review; IPS enforcement requires separate governance, capacity and reliable failure handling. Correlate with firewall policy decisions, authentication, endpoint process and file logs, change tickets, asset inventories and service health. SIEM (such as an appropriate Elastic setup or restricted Splunk Free for offline learning) may consolidate records. No paid tools are required. Packet tools cannot see all endpoint behavior or plaintext inside correctly encrypted sessions. A negative alert is not proof of safety, and a positive alert is not proof of compromise. Check sensor coverage and rule quality; read actual packet metadata and independently compare data sources.

## Classroom resources

[Eight technical chapters, command reference, diagrams, three interactive views and offline CSV lab](Section-04-The-Analysis-Process/README.md). All examples are optional and original; no live capture or deployment is necessary.

## Independent references

- [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf) (historical sensor placement and behavior-analysis design guidance).
- [Cisco SPAN](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/mgmt/management-configuration-guide/span.pdf).
- [Wireshark statistics](https://www.wireshark.org/docs/wsug_html_chunked/ChUseStatisticsMenuSection.html), [capture configuration](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html), [capture filters](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html), [display filters](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkDisplayFilterSection.html).
- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html).
- [Elastic flow monitoring](https://www.elastic.co/docs/reference/beats/packetbeat/configuration-flows), [Splunk free license details](https://www.splunk.com/en_us/download.html).

## Section checkpoint

Theory documented. No question, assigned target, mandatory practical, live capture or learner installation appears in this section. Optional exercises remain in the repository. The learner has supplied Section 4, but no new numerical completion percentage or Section 3 answer acceptance has been supplied. Mark Complete & Next in HTB and provide the actual Section 5 source.
