# Section 05 — Analysis in Practice

[Module index](README.md) | [Expanded classroom](Section-05-Analysis-in-Practice/README.md) | [Section 04](04-The-Analysis-Process.md)

## Learning objectives

Scope an investigation, distinguish descriptive, diagnostic, predictive and prescriptive analysis, choose evidence sources and filters, interpret transfer evidence, recognize patterns with context, and make defensible recommendations. The supplied lesson has no mandatory practical or assessment question; 20 section XP is displayed, not verified earned.

| Analysis type | Central question | Example deliverable |
|---|---|---|
| Descriptive | What happened and what is in scope? | UTC window, assets, hypotheses |
| Diagnostic | Why did the observed event occur? | Correlated packet and endpoint evidence |
| Predictive | What may occur next? | Baseline-based risk estimate with uncertainty |
| Prescriptive | What should authorized responders do? | Containment, remediation and validation plan |

## Investigation workflow

The course scenario scopes suspected file downloads to 192.168.100.0/24, HTTP and FTP, historical 48 hours and next two hours. The candidate filenames and domain are indicators to search, not confirmed malware. Establish permission and sensor coverage, obtain historical PCAP/flow records and approved prospective traffic, preserve originals, narrow the working view, examine protocol exchanges and correlate with endpoint telemetry. A 50-hour combined window does not mean historical packets can be recreated from flow records.

In Wireshark, `http.request.method == "GET"` selects decoded HTTP GET requests; `ftp-data` selects decoded FTP data traffic. Use capture filters for acquisition and display filters for inspection. Verify HTTP response, reconstruction and byte completeness, FTP control negotiation and transfer completion; a request, filename, port, response code or signature alone cannot establish successful download, file creation or execution. Encryption and capture gaps limit visibility.

Take UTC notes with sensor, capture hash, original frame and stream identifiers, suspicious hosts, missing evidence, hypotheses and reviewer. Compare with representative role-aware baselines. Recurring internet communication may be a C2 lead or normal health checks. Changed User-Agent, novel internal communication, new ports and reduced frequency can be worth investigating; evaluate organizational context. A prediction is a quantified or qualified forward-looking estimate, not simply note-taking.

Recommend approved actions proportionate to the evidence, e.g. isolate confirmed compromised endpoints, preserve evidence, address root cause, recover and validate. Seek peer review. Revisit captures when new authorized scope or hypotheses arise; document lessons learned and ownership.

## Effective investigation

- Environment: accurate asset inventory, network maps, authorized services and business roles.
- Placement: relevant edge/segment/host observation; absence of evidence does not prove absence.
- Persistence: long enough observation and appropriate historical data to catch infrequent events.
- Approach: begin with common HTTP(S), FTP, mail, TCP/UDP, then remote access (SSH/RDP/Telnet), internal relationships and unusual patterns. Correlate Wireshark/tcpdump with Zeek, Snort, Security Onion, firewall and SIEM evidence.
- Reporting: distinguish observed facts, inference, uncertainty and recommended versus completed actions.

## References

[Wireshark HTTP fields](https://www.wireshark.org/docs/dfref/h/http.html), [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html), [Wireshark export](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html), [Zeek connections](https://docs.zeek.org/en/current/reference/logs/conn.html), [Zeek file analysis](https://docs.zeek.org/en/current/reference/logs/files.html), [MITRE ATT&CK T1071](https://attack.mitre.org/techniques/T1071/), [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final).

## Checkpoint

Learner supplied Section 5 at 26.67% platform progress (four of fifteen indicated complete). No separate per-question acceptance audit. No mandatory question, graded lab, installation or live capture. Optional practice is available in the classroom. Mark Complete & Next, then supply actual Section 6/15.
