# Connection flags and local plaintext

[Examples index](../README.md)

Prerequisite: generate mixed.pcap using the Section 7 original offline tool.

```bash
tcpdump -nn -r mixed.pcap 'tcp[tcpflags] & tcp-syn != 0'
tcpdump -nn -r mixed.pcap 'tcp[tcpflags] & (tcp-syn|tcp-ack) = tcp-syn'
tcpdump -nn -r mixed.pcap 'tcp[tcpflags] & (tcp-syn|tcp-ack) = (tcp-syn|tcp-ack)'
tcpdump -nn -A -l -r mixed.pcap 'tcp' | grep -F HELLO
```
Expected SYN-any 2, SYN-without-ACK 1, SYN+ACK 1, HELLO present in one TCP record. Relative sequence output may vary; add `-S` for absolute values. Do not rely on grep to reconstruct split messages or decode encrypted data; do not use private real payloads for this exercise. No credentials or live sessions.
