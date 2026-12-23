# IDS, IPS, SIEM and manual incident triage

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

NTA captures or summarizes observations. IDS detects and alerts on suspicious patterns; IPS may enforce a blocking policy inline. Firewalls apply policy and can supply decision logs. Endpoint/host logs help attribute network activity to processes, users, authentication and system changes. SIEM platforms aggregate and correlate events across sources. Signatures are valuable but cannot replace asset and business context; encrypted content, gaps, false positives and evolving behaviors limit coverage.

| Evidence | Question it addresses |
|---|---|
| Flow/packet record | Who communicated, when, how much, and observable protocol behavior? |
| Firewall log | Permit/deny, rule and translated addresses? |
| Host/EDR log | Process, executable, user and file change? |
| Authentication log | Account, success/failure and source? |
| Change/asset inventory | Expected service, role and approved maintenance? |

Elastic Stack terminology: Elasticsearch indexes and searches; Logstash can transform/route; Kibana visualizes and queries; Packetbeat can export network flow and transaction events. Avoid double-counting periodic updates; for final flow events Elastic documents filtering `flow.final:true` (check actual installed schema). Splunk is another log platform; its vendor advertises a restricted standalone free license after trial, not unlimited production SIEM or all alerting capabilities. No commercial stack is required here; use Python CSV, tshark or existing free tools.

### Fictional alert triage

Two user endpoints exchange TCP 445/8080 while helpdesk reports latency. Record this as a role-policy mismatch candidate, not confirmed lateral movement. Check approved peer sharing, inventory, change tickets, host process/security records and file provenance. High-priority unapproved Internet-facing RDP, SSH or Telnet may warrant review, but authorized administrative sources and approved jump hosts can be legitimate. Telnet normally offers no transport confidentiality; prefer approved secure administration. Require corroboration before incident declaration or disruptive containment.

### Optional exercise

Prepare one ticket with UTC window, sensor, flow key, baseline delta, confidence, alternatives, requested owner checks and follow-up. Use only the fictional dataset. Do not attempt to block devices or modify networks. After simulated resolution, specify how you would measure recovery.

References: [NIST design guidance](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf), [Elastic flow documentation](https://www.elastic.co/docs/reference/beats/packetbeat/configuration-flows), [Splunk license limits](https://www.splunk.com/en_us/download.html).
