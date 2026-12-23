# Prepare a decision-ready report

[Examples](../README.md) | [Classroom](../../README.md)

Fill the incident report template for the synthetic case. State facts: routine HTTP health check, unusual harmless status exchange, TCP 3389 connection without application payload, unrelated synthetic audit records. Inference: deviations require context, no evidence of a malicious shell or authenticated RDP application session in the PCAP. Ask for approved process and change-ticket corroboration; no containment action is justified by port alone. Preserve source hash and report unknowns.

## Validation

Record scope, filters, times, relevant frame or event IDs and limitations. Use only the original synthetic artifacts. Remove only your disposable outputs if no longer needed.
