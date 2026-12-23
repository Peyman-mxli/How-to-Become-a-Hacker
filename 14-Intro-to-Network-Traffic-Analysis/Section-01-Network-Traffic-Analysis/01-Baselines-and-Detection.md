# Baselines, anomalies and evidence

[Class index](README.md)

## Learn to reason from signals, not guesses

NTA includes full packet capture, metadata summaries (flows), and correlation with other telemetry. Packet payloads may expose sensitive data; a flow typically records endpoints, protocol, timing, byte and packet counts rather than the entire content. Neither guarantees complete visibility. Start with a precise question: "Why did connection success drop at 09:00?" rather than "Find anything suspicious."

## Baseline design

1. Inventory approved asset roles, network zones and expected service relationships.
2. Select comparable observation periods (hour/day, maintenance versus business time) and capture points.
3. Track distinct peers, service mix, connection attempts/completions, total bytes and errors. Record visibility limits and capture drops.
4. Calculate median and a baseline range or percentile over sufficient history. Avoid claiming a universal threshold.
5. Review changes with asset owners, then label anomalies for investigation.

Example synthetic observations for six five-minute windows: 4, 3, 5, 4, 6, 5 distinct destination ports. Median = (4 + 5)/2 = 4.5. A seventh window with 24 ports is approximately 5.33 times this median; it suggests investigation, not proof of a scan. A legitimate deployment may open multiple ports. Denominator, device type and timing matter.

| Indicator | Benign explanation | Corroborating source |
|---|---|---|
| Initial SYN burst | Scheduled inventory or unreachable service | Approved change calendar, firewall and endpoint logs |
| Unexpected destination | New approved provider or changed DNS | Service inventory and DNS logs |
| Repeated connection resets | Restart or overloaded service | Application and OS logs |
| High outbound bytes | Backup or release | Backup job records |
| Plaintext where TLS is expected | Misconfigured test service | Endpoint configuration and reverse proxy logs |

## Incident reasoning

Preserve original timestamps and time zones. Observe, hypothesize, validate, assign confidence and document alternatives. A lack of visible SYN-ACK can result from asymmetric visibility. An alert needs context, triage and a traceable evidence record. Compare post-remediation window to matched baseline rather than declaring success after one quiet minute.

## Optional exercise

Use the baseline interactive view and change the synthetic port count; explain why threshold crossings are not definitive. Create a local spreadsheet with columns UTC, asset_role, unique_dst_ports, attempts, completed, bytes and change_ticket. Mark fictional scheduled maintenance; rerun the comparison excluding that annotated period. Expected: a changed baseline is explainable, not merely a higher detection threshold. No data collection required.

Review: What is a useful baseline? Comparable time windows for a particular asset role and vantage point. Why is port number alone insufficient? Services can run on different ports and traffic may be encapsulated.

Reference: [IANA registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml).
