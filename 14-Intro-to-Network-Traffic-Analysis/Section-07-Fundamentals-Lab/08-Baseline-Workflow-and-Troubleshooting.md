# Incident triage, baselines and troubleshooting

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Applied workflow
Establish approved scope and capture point, record tool/interface versions, collect a bounded sample, preserve it, inspect working views and summarize observable facts. Local loopback is a functional test; production baselines require representative roles, approved locations, varied windows and historical context. A rare internal flow, unexpected endpoint or recurring connection can be a lead but not proof of a backdoor. Correlate with asset inventory, application logs and endpoint telemetry. Do not scan or intercept unrelated systems.

## Troubleshooting checklist
Missing command: inspect PATH and approved package state. Interface not listed: inspect current VM namespace and capture permissions. No traffic: check that listener started before local traffic generator and correct protocol filter; stop if sufficient time elapsed. Permission issue: do not make capture tools or private data globally writable. Unreadable PCAP: verify creation finished, file exists, and supported link type. No TCP numbers: determine whether packets are actually TCP. Unexpected grep count: inspect multiline verbose output and prefer BPF selection. Validate unknown observations with a known local fixture.

## Optional exercise
Record a compact evidence table: command, fixture hash, interface (offline), selected counts, expected versus observed, and limitations. Ask a peer to reproduce it. Document that offline data is synthetic, not a real incident or enterprise baseline. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [BPF grammar](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)
