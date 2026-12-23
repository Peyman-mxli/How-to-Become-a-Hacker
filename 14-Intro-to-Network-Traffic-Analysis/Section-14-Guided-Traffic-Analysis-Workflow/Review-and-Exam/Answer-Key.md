# Explained model answers and marking rubric

[Exam](Exam.md) | [Classroom](../README.md)

Maximum 60; suggested review threshold 48 (80%), not an HTB requirement. Accept equivalent correct reasoning.

## Question 1

A workstation begins contacting a new high port during a maintenance window. Write a scoped issue statement and two hypotheses.

State observed deviation, host/time and goal (2); approved maintenance and unauthorized service alternatives (2); verify independently (1).

## Question 2

Why retain original ZIP and PCAP hashes separately?

Different byte artifacts (2); integrity comparison and custody (2); hash does not prove legitimacy (1).

## Question 3

A capture shows 90 total and 14 displayed frames. What is the file's count? Explain.

90 (2); display filter selects subset (2); report filter and scope independently (1).

## Question 4

Write a filter for both directions between 192.0.2.10 and 192.0.2.20, restricted to TCP.

ip.addr == 192.0.2.10 && ip.addr == 192.0.2.20 && tcp (4); both addresses and TCP rather than direction (1).

## Question 5

Why is a high-numbered port alone insufficient to establish a malicious shell?

Port is transport metadata not application proof (2); legitimate custom service alternative (2); corroborate payload/process (1).

## Question 6

A connection shows SYN, SYN-ACK and ACK to TCP 3389 but no payload. What is established?

TCP session established (2); no evidence of RDP authentication or shell (2); seek independent logs/decoder (1).

## Question 7

A suspected command appears in one direction of a stream. What must you verify before asserting success?

Check response/direction and completeness (2); independent host event/state (2); do not execute it (1).

## Question 8

Which Windows audit events indicate account creation, local group membership addition and successful logon?

4720 (1); 4732 (1); 4624 (1); inspect group and logon type/authorization to interpret (2).

## Question 9

Two events occur three seconds apart with different identities. Can causality be inferred?

No from timing alone (2); session, host, account/process correlation (2); clock skew/coverage caveat (1).

## Question 10

Management asks for isolation after a metadata alert. How should an analyst respond?

Escalate evidence and assess confidence/business impact (2); preserve evidence and obtain authorization (2); no automatic action (1).

## Question 11

Why might missing traffic after containment fail to prove recovery?

Monitoring or route/visibility changed (2); verify remediation independently (2); bounded continued monitoring (1).

## Question 12

List the essential components of a concise incident report.

Scope/time, sources/hashes, facts and frame/event references, hypotheses and limitations, impact/recommended action/owner (one mark each).

## Authoritative references

- [NIST SP 800-61 Rev. 3: Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [HTB network traffic analysis overview](https://www.hackthebox.com/blog/network-traffic-analysis)
- [Wireshark capture properties](https://www.wireshark.org/docs/wsug_html_chunked/ChStatSummary.html)
- [Wireshark conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Wireshark display filter reference](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Wireshark follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Wireshark Expert Information](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvExpert.html)
- [Microsoft event 4720: account created](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4720)
- [Microsoft event 4732: security-enabled local group membership](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732)
- [Microsoft event 4624: successful logon](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624)
- [MITRE ATT&CK T1136: Create Account](https://attack.mitre.org/techniques/T1136/)
- [MITRE ATT&CK T1021.001: Remote Desktop Protocol](https://attack.mitre.org/techniques/T1021/001/)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
