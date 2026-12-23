# BPF, analysis workflow and evidence retention

[Class index](README.md)

## BPF mechanics

libpcap compiles an expression to a packet-selection program. Depending on platform, filtering can happen in kernel space or on captured records in a reader. The expression is not a general protocol decoder; distinguish classic packet filtering from eBPF, which has broader programmable uses. A capture expression can discard packets before saving them; a display expression in Wireshark works on decoded packet fields and can be changed without altering the original file.

- Type qualifiers: host (endpoint address), net (address prefix), port (transport port).
- Direction qualifiers: src, dst, or either by default where applicable.
- Protocol qualifiers: tcp, udp, ip, ip6, arp.
- Boolean operations: and, or, not, parentheses. Always quote shell expressions that contain spaces or shell metacharacters.

Examples with the local fixture:

| Expression | Expected packet records |
|---|---|
| `tcp` | 8 TCP packets |
| `udp` | 1 UDP DNS query |
| `tcp port 80` | 5 records (both directions) |
| `tcp dst port 80` | 3 records (client to server) |
| `host 192.0.2.10 and udp` | 1 record |
| `tcp and not port 80` | 3 synthetic initial SYNs |

Capture filtering has limitations when traffic is fragmented, encrypted or encapsulated; decoded display filters are often better for protocol fields, and a capture filter cannot recover excluded packets. In live environments, record expression, snap length, capture/interface metadata, dropped packet counts, time range and time zone.

## Methodical workflow

| Stage | Question | Evidence/decision |
|---|---|---|
| Ingest | What approved observation point and window address the investigation? | Preserve raw evidence and hash; document collection limits |
| Reduce noise | Which traffic obscures the question? | Reversible display filters; preserve multicast/broadcast if relevant |
| Analyze | Is a service behaving normally, and is encryption expected? | Peer/port/protocol, flags, timing, identity and endpoint logs |
| Detect and alert | Error, benign change or credible threat? | Hypothesis, alternative explanation, confidence, IDS findings |
| Fix and monitor | Did an approved change resolve the cause? | Compare comparable windows and service health, record results |

In a production incident, incomplete evidence should not be declared malicious. For example, an HTTP 500 visible in a clear synthetic response points to a server error, but nothing about whether an attacker caused it. HTTPS payload status codes generally are not visible without approved endpoint telemetry or authorized decryption. The fixture uses HTTP 200; no incident is asserted.

Optional practice: open the offline classroom filter view, compare its simplified selectors, and predict the packet count before testing in a packet analyzer. Write down an alternative explanation for each anomaly and one source needed to resolve it. The view does not execute real BPF.

References: [pcap-filter](https://manpages.ubuntu.com/manpages/bionic/man7/pcap-filter.7.html), [Wireshark capture filters](https://wiki.wireshark.org/CaptureFilters), [Wireshark display filters](https://www.wireshark.org/docs/man-pages/wireshark-filter.html).
