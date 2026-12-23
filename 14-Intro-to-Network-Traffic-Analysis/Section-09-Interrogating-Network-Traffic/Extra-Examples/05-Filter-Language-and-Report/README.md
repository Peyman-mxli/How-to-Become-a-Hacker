# Compare BPF versus display selection

[Examples index](../README.md)

Prerequisite: companion original generator and verifier, running in a private directory. The expected results describe only training.pcap.

```bash
tcpdump -nn -r training.pcap 'tcp port 80'
tshark -n -r training.pcap -Y 'tcp.port == 80'
tshark -n -r training.pcap -Y 'http.request or http.response'
sha256sum training.pcap
```
Expected 11 TCP/80 records in the first two selections; four decoded HTTP message records in the third if the installed HTTP dissector decodes this stream normally. BPF only inspects packet-level conditions; display filters use protocol dissection, including context and reassembly when available. Verify actual analyzer output, not merely the model. Report original hash, source, filter, frame range, claim and uncertainty; clean up only disposable generated files.
