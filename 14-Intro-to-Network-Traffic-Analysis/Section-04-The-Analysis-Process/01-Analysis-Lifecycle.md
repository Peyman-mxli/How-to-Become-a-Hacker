# Analysis lifecycle and operational troubleshooting

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

Define an incident hypothesis before collecting anything. Record owner, UTC window, affected hosts, authorized interfaces, acceptable capture scope and expected services. Network traffic analysis supports availability as well as detection: correlate retransmissions, handshake durations, DNS response timing, resets and application errors with deployment events and infrastructure counters. One pcap cannot independently establish the root cause.

| Phase | Artifact | Validation |
|---|---|---|
| Scope | Ticket and written authorization | Approved source and retention |
| Collect | Capture or flow snapshot | Correct interface, direction, time, drops |
| Reduce | Saved display filter or derived file | Preserve original and count excluded packets |
| Analyze | Observations and competing hypotheses | Validate at multiple layers |
| Escalate | Evidence-backed ticket | Separate fact from classification |
| Fix and review | Authorized change and matching post-change measurement | Compare like-for-like periods |

A TCP SYN retransmission may indicate loss, filtering, asymmetric visibility or an unavailable service. A short DNS round trip with a long HTTP response suggests looking above the transport layer, not blindly blaming the LAN. Compare both client/server observations, time synchronization and service logs. If an alert is absent, verify sensor health before concluding traffic is benign.

### Optional offline exercise

Open the classroom dataset. Record the symptoms and propose three competing explanations for the unusual peer traffic. Explicitly mark packet payload, identity and process evidence as absent; then write a ticket with separate facts and hypotheses.

### Troubleshooting

If timestamps disagree, compare UTC conversion, clock drift and capture timestamps. If there is no traffic, verify the selected segment and known-good traffic before searching for anomalies. Recheck after a change under the same capture conditions.

Reference: [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf), historical design guidance rather than a current operational guarantee.
