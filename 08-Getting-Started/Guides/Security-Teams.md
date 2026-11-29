# Security teams and collaboration

[Lesson](../01-Infosec-Overview.md) | [NIST CSF](https://www.nist.gov/cyberframework)

Red team: authorized adversary simulation, control validation, reporting. Penetration tests focus on scoped weaknesses; objective-based red team exercises often evaluate detection/response. Blue team: risk analysis, hardening, policies, vulnerability management, telemetry, triage, containment, recovery. Purple teaming is a collaborative improvement practice; it need not be a separate team.

Workflow: agree scope and objective -> prepare controlled scenario -> observe authorized telemetry -> compare expected and actual detection -> improve control -> retest -> report evidence. Example: a synthetic test account produces repeated failed logins in a staging application with approval. Defensive staff check whether an alert, timestamp and correlation identifier appear, without exposing credentials. If no alert, inspect approved logging configuration, ingestion delay, filtering, time synchronization and thresholds; retest with the same test scenario and document findings. This is a defensive example, no live testing.

Example tools: Nmap for scoped service inventory, Burp Suite Community or ZAP for authorized application review, Wireshark for permitted capture, Suricata for network detection, Wazuh for security monitoring. See [tool reference](Infosec-Tool-Reference.md). No installation required now. In a real engagement prohibit unauthorized systems, destructive actions and sensitive data collection; agree stop and escalation contacts. Red and blue deliverables should connect evidence to remediation and organizational resilience.

UniTrack: assess login policy and monitor synthetic denied requests; ProTrack-MX: test access policy in staging and compare logs with expected behavior. No project assessment performed. Successful alert does not prove prevention; blocked test does not prove detection. Keep the two observations separate.
