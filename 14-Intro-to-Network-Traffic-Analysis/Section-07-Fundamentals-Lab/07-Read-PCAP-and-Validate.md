# Read, interpret and verify captured evidence

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Inspection stages
Use `file mixed.pcap`, `stat -c '%s bytes' mixed.pcap`, and `sha256sum mixed.pcap` on Linux. file identifies format heuristically; stat reports size; SHA-256 establishes a reproducible integrity fingerprint, not authenticity alone. Read capture with tcpdump -nn -r and then compare verbose and hex output. -r reads, not modifies; ordinary file permission is sufficient. Use sudo only when authorized and required. Compare a hash before and after reading.

## Interpreting records
TCP endpoints, flags, sequence and ACK indicate transport state. ICMP echo request/reply shows network control messages; UDP port pairs identify transport endpoints but do not prove a specific app. Missing frames, checksum offload, truncation, capture start midstream or encrypted payload limit interpretation. Use the fixture TCP frames to compare absolute values and relative display. If your local saved file only contains ICMP, report that TCP comparison is not possible on that file; use a separate original TCP fixture instead of inventing values.

## Optional exercise
Read mixed.pcap using numeric absolute sequence display and hex bytes; then run `python3 verify_mixed_pcap.py mixed.pcap` to confirm nine records with known TCP, UDP and ICMP counts. Compare hashes; clean up only generated files. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293)
