# Switches, formatting and relative TCP values

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Distinguish display and collection
-v, -vv, -vvv request greater protocol detail. -X shows hex/ASCII without link header; -XX includes it. -nn requests numeric names. -S requests absolute TCP sequence values; omitting -S normally permits relative numbers after a reference is established, though the first value can be absolute. -c limits matching packets, -s limits bytes per packet, BPF selects which packets enter analysis or capture. Formatting switches do not change raw packet content written to a capture.

## Optional offline examples
```bash
tcpdump -nnvX -r mixed.pcap
tcpdump -nnS -r mixed.pcap 'tcp'
tcpdump -nn -r mixed.pcap 'tcp'
```
-r reads stored input; the expression tcp selects TCP. Compare sequence ranges and ASCII (the lab payload contains HELLO). The source's challenge refers to relative numbers; do not use -S for that comparison. ICMP has echo identifiers and echo sequence counters, not TCP sequence/ACK fields. Ensure the TCP fixture is used for the relative comparison. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293)
