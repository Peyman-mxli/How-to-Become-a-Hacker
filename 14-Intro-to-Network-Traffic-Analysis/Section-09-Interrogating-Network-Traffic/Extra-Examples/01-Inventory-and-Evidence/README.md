# Inventory and preservation

[Examples index](../README.md)

Prerequisite: companion original generator and verifier, running in a private directory. The expected results describe only training.pcap.

```bash
python3 generate_training_pcap.py training.pcap
python3 verify_training_pcap.py training.pcap
sha256sum training.pcap
tcpdump -nn -r training.pcap -c 5
tcpdump -nn -r training.pcap 'tcp' | wc -l
tcpdump -nn -r training.pcap 'udp' | wc -l
```
Expected fixture: 17 records, 11 TCP and 6 UDP. First five are DNS packets. Compare the checksums and counts; -c limits the sample, not the original. Recompute the hash at end. If tcpdump is absent, the independent parser validates this fixture; it is not a replacement for packet-analyzer execution. No live traffic.
