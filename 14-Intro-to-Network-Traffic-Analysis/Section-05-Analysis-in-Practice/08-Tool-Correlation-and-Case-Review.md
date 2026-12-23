# Tool correlation, peer review and iterative investigation

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Complementary tools
Wireshark and TShark inspect packets and fields; tcpdump acquires or reads packet captures. Zeek produces structured transaction/connection logs; Snort can detect traffic matching configured rules; Security Onion integrates monitoring components and requires deployment resources. Firewalls record policy and connection metadata, and SIEM systems correlate available logs. None guarantees complete visibility. Free/community tools suffice for these offline exercises; check current platform requirements before deployment.

## Iterative workflow
Start with scope, collect evidence, filter, inspect, correlate, summarize, recommend actions and validate. Reopen collection and filtering when new facts arise; for example, an endpoint report identifying a second host may justify an approved review of prior traffic. Preserve original evidence and separately record revised hypotheses. Peer review helps catch misleading filters, selective time ranges and mistaken identities.

## Applied project example
For a fictional UniTrack deployment, compare normal TLS client-to-app traffic with reverse-proxy access logs and authentication logs; avoid displaying secrets, student records or payloads. An unexpected connection is a lead, not a finding until corroborated. Never enable capture or change production configuration merely for this lesson.

## Optional exercise
Use the fixture and interactive classroom to classify observations as request-only, response observed, or periodic lead. Write a short incident ticket and ask a peer to identify missing evidence. Review [TShark](https://www.wireshark.org/docs/man-pages/tshark.html), [Zeek](https://docs.zeek.org/en/current/reference/logs/conn.html) and [NIST](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
