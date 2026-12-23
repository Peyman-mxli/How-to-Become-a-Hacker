# Compare capture and display filter intent

[Examples index](../README.md)

Use the original Section 9 training.pcap generated locally. For live capture an appropriate BPF would be `tcp port 80` (do not start live traffic in this exercise). Compare the saved file using tools:
```bash
tcpdump -nn -r training.pcap 'tcp port 80' | wc -l
tshark -n -r training.pcap -Y 'tcp.port == 80' -T fields -e frame.number | wc -l
tshark -n -r training.pcap -Y 'http.request' -T fields -e frame.number -e http.request.method -e http.request.uri
```
Expected fixture: 11 port-matching TCP records; two decoded request messages (GET /health, POST /report) if decoder operates normally. The first two count packet-level criteria; third selects application messages. These expected results are not runtime results on installed analyzers; compare your actual output. If no HTTP decoded, inspect TCP stream/reassembly settings before changing Decode As. Never substitute BPF syntax into the display filter field.
