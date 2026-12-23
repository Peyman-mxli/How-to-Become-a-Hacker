# Preserve original evidence when exporting a subset

[Examples index](../README.md)

Prerequisite: generate mixed.pcap using the Section 7 original offline tool.

Choose a new private destination; abort if the destination already exists. A text digest is not a backup.

```bash
sha256sum mixed.pcap > original.sha256
test ! -e tcp-only.pcap && tcpdump -nn -r mixed.pcap -w tcp-only.pcap 'tcp'
sha256sum -c original.sha256
tcpdump -nn -r tcp-only.pcap | wc -l
sha256sum tcp-only.pcap
```
Expected original validation OK, subset 5, separate hash. The test avoids overwriting ordinary existing files; use a private directory to avoid concurrent races. A filtered export loses the other four records; it is a derived artifact, not equivalent evidence. Record filter, date and source digest. Clean up only the disposable export/hash when no longer needed, never the evidence original.
