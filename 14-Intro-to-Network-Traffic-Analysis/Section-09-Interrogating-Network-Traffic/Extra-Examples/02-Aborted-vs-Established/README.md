# Detect the first complete handshake

[Examples index](../README.md)

Prerequisite: companion original generator and verifier, running in a private directory. The expected results describe only training.pcap.

```bash
tcpdump -nn -S -r training.pcap 'tcp'
tcpdump -nn -S -r training.pcap 'tcp port 51000'
tcpdump -nn -S -r training.pcap 'tcp port 51001'
tshark -n -r training.pcap -Y 'tcp.flags.syn == 1' -T fields -e frame.number -e tcp.stream -e tcp.srcport -e tcp.dstport
```
Expected: frames 7–9 are SYN, SYN-ACK, RST for port 51000. Frames 10–12 are SYN, SYN-ACK, ACK for client port 51001. Validate sequence arithmetic (1000 → 1001, 9000 → 9001), then verify final ACK has no RST. The first SYN timestamp is 1700000000.010000 in the completed flow; final ACK timestamp is 1700000000.012000. The first attempt occurred earlier. An isolated SYN-ACK does not settle the question.
