# Worked example — Build a baseline and separate an anomaly from evidence

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Scenario
A fictional fleet has a standard web client, resolver and backup service. During a 60-second sample, client .10 generates 30 DNS transactions (baseline 20–40), 12 web connections (baseline 8–15) and one previously unseen connection to an internal workstation. The new peer flow is the triage lead; the larger DNS count is within baseline. No malware is confirmed.

## Work through the example
1. Record the observation window, source and whether capture was sampled. Map hosts to roles.
2. Compare each relationship to *comparable* normal observations. Do not treat large traffic as inherently suspicious.
3. Use the existing classroom's synthetic fixture (see [generator](../../make-fixture.py)); consult its main instructions for exact input and output file names. Use Wireshark Protocol Hierarchy and Conversations or `tshark -r your-owned-fixture.pcap -q -z conv,tcp` (-r input, -q suppress routine output, -z statistics specification). File name is a placeholder for the generated fixture.
4. Record observations separately: source, destination, protocol, bytes/packets and interpretation. Consult authorized inventory and logs.

## Expected conclusion
New peer communication deserves ownership/process validation; no conclusion about compromise is supported from novelty alone. Synthetic fixture analysis is optional and does not represent the fictional baseline counts. If TShark absent, complete the reasoning by hand. Preserve original bytes. [Tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
