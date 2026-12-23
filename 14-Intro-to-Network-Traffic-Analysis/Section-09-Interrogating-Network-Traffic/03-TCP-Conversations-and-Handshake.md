# Distinguish attempted and completed TCP conversations

[Classroom index](README.md)

## Task 3: identify TCP client and server using packet direction

A TCP tuple is source IP, source port, destination IP and destination port (plus protocol). Reverse the endpoints to identify replies. The initiator sends SYN; the responder sends SYN+ACK; the initiator's ACK acknowledges the responder's initial sequence plus one. SYN consumes one sequence number. The final ACK may carry data. Ports are clues, not the sole basis for roles. A reset before final ACK is not a completed handshake.

```bash
tcpdump -nn -S -r capture.pcap 'tcp'
tcpdump -nn -r capture.pcap 'tcp[tcpflags] & (tcp-syn|tcp-ack) = tcp-syn'
tcpdump -nn -r capture.pcap 'tcp[tcpflags] & (tcp-syn|tcp-ack) = (tcp-syn|tcp-ack)'
tshark -n -r capture.pcap -Y 'tcp.flags.syn == 1' -T fields -e frame.number -e tcp.stream -e ip.src -e tcp.srcport -e ip.dst -e tcp.dstport -e tcp.flags
```
The first command shows the full stream, numeric endpoints and absolute wire sequence numbers. The next two isolate initial SYN and SYN+ACK candidates. A nonzero mask with 0x12 tests either bit, NOT both; equality with the whole mask tests both. An isolated SYN+ACK is not proof of completion. Use the stream index from the last command: `tshark -n -r capture.pcap -Y 'tcp.stream == 0'`; replace 0 with the observed stream index, which is local to the file/analysis. For tcpdump filter on the specific two endpoints and ports in both directions.

Illustrative original training flow: first client port 51000 attempts TCP/80 and resets; later client port 51001 sends SYN (seq 1000), receives SYN-ACK (seq 9000, ack 1001), and sends ACK (seq 1001, ack 9001). The second flow is the first complete ordinary handshake in the training fixture. This deliberately illustrates why the first attempt is not necessarily the first established flow. Inspect both directions, sequence values, retransmissions, ordering, capture loss and RST. Do not claim establishment from just a TCP port pair.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
