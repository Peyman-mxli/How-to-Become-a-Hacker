# Direction and transport port selection

[Examples index](../README.md)

Prerequisite: generate mixed.pcap using the Section 7 original offline tool.

Create the fixture with the linked generator, then count single-line summaries.

```bash
tcpdump -nn -r mixed.pcap 'host 192.0.2.10' | wc -l
tcpdump -nn -r mixed.pcap 'src host 192.0.2.10' | wc -l
tcpdump -nn -r mixed.pcap 'tcp src port 8080' | wc -l
tcpdump -nn -r mixed.pcap 'tcp dst port 8080' | wc -l
```
Expected: 9, 5, 2, 3 respectively. The host participates in every frame; five are sent by it. Compare request destination versus response source. `tcp port 8080` combines both and returns five. If count differs, ensure fixture version and no multi-line switches; never assume a production flow has these counts. No file changes except original generated fixture.
