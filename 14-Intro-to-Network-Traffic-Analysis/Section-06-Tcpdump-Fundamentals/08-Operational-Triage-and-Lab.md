# Operational workflow and independent lab

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Workflow
Scope and authorize; locate a useful interface or existing capture; preserve source hash; choose display flags; select narrow BPF; examine timestamp, protocol, endpoints, flags, sequence/ACK, options, payload, and capture completeness. If apparent DNS queries follow address resolution, check whether your own analyzer generated them. TCP packets with high ports and data are not automatically hostile. Review source/destination roles and correlate with host logs. A Bash pattern detector can generate leads but is not a validated IDS/IPS; automatic blocking can disrupt legitimate users and requires authorization, evaluation and rollback.

## Offline practice
Run the included Python generator, inspect file hash and metadata and use read-only tcpdump commands. Explore `tcpdump -nn -r training.pcap 'tcp and port 8080'` versus `tcpdump -nn -r training.pcap 'udp'`. The port qualifier matches either endpoint; and combines requirements. Expect five TCP records and no UDP in this fixture. The filter narrows output, not the original file. Compare -X vs -XX, relative vs absolute sequence, -v vs -q, and -c 2. Record expected versus measured results. Do not use actual HTB assessment data in public documentation.

## Review
Why might a connection be missing? Wrong sensor, encrypted/undecoded protocol, dropped or truncated bytes, narrow filter, or capture time. Why not equate port 8080 with HTTP? Ports are conventions; this fixture carries plain inert bytes rather than a real HTTP transaction. Cleanup only your generated training.pcap; retain source generator and notes. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [BPF](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)
