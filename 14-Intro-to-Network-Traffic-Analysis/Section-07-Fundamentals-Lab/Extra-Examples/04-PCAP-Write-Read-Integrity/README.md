# Worked example — Preserve and compare an offline capture

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Preparation
Download the generator/verifier in a private empty directory. Both are linked in the [classroom index](../../README.md). Create the synthetic fixture as specified there, then run these from that directory.

```bash
python3 generate_mixed_pcap.py mixed.pcap
sha256sum mixed.pcap
stat -c '%s bytes' mixed.pcap
tcpdump -nnS -r mixed.pcap 'tcp'
tcpdump -nnvX -r mixed.pcap 'tcp'
sha256sum mixed.pcap
python3 verify_mixed_pcap.py mixed.pcap
```
sha256sum hashes bytes; stat prints file length; -S absolute sequence display; -v verbose fields; -X hex and ASCII; -r read; tcp filters transport. The classic synthetic PCAP is 627 bytes, with nine total frames. TCP comparison uses five records, including five payload bytes HELLO; final peer ACK 100006. Digest should match before and after. On a rerun choose a fresh directory because generator refuses to overwrite. If actual tool missing, independently parse fixture with verifier and mark analyzer step not executed.

## Optional live extension
Only if explicitly authorized, capture own loopback using the bounded previous example with a fresh private output path and binary writer. Read the same capture after collection is finished; ICMP alone has no TCP sequence fields. Do not post real captures publicly. Clean up generated files only.
