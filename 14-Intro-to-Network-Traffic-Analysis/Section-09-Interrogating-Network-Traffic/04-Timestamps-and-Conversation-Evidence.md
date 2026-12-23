# Timestamps and correlated conversation evidence

[Classroom index](README.md)

## Task 4: timestamp a confirmed conversation and correlate DNS

A PCAP timestamp records observation at the capture point. Distinguish SYN initiation time, final ACK establishment observation and first application request time; all are different milestones. Use a consistent timezone and retain original timestamp precision. Classic PCAP may use microsecond or nanosecond precision. A timestamp is not necessarily the exact time a remote application acted.

```bash
TZ=UTC tcpdump -nn -tttt -S -r capture.pcap 'tcp'
tcpdump -nn -tt -r capture.pcap 'tcp'
tshark -n -r capture.pcap -Y 'tcp' -T fields -e frame.number -e frame.time_epoch -e tcp.stream -e tcp.flags -e tcp.seq_raw -e tcp.ack_raw
```
`-tttt` prints full date/time in the local timezone (here UTC via environment assignment); `-tt` renders numeric epoch seconds, useful for reproducibility; `-S` prints raw TCP sequence values. TShark fields expose stable frame number and exact epoch text. Compare frame order and time; when captures contain reordering or multiple sources, time and file order can differ. Match the tuple and sequence progress; note both start and final ACK timestamps explicitly rather than conflating them.

Historical DNS answers must be taken from the same capture, not present-day DNS. Verify requested name, transaction ID, query type, response flag and client/server direction. DNS could return multiple IPv4/IPv6 answers, an alias chain, errors or cached answers. Packet destination of the subsequent TCP connection corroborates the association but does not by itself prove what URL was requested. Use HTTP Host and URI if available, or TLS metadata where allowed. Record DNS TTL and capture time if needed and state if no answer permits a conclusion.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
