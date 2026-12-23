# Professional evidence-based reporting

[Classroom index](README.md)

## Consolidate seven required tasks

Start with an unfiltered read; inventory protocols, hosts and ports; group conversations; distinguish attempted from completed TCP handshake; timestamp and correlate DNS; list requests and record types; analyze HTTP methods/status and server evidence. A result should name the original file hash, observation time, evidence frame numbers, command, result, uncertainty and confirmation step. State the difference between an external answer candidate, tool output from the learner's own capture, and actual platform acceptance. The specific HTB file has not been supplied to the author; no Academy results are asserted here.

| Evidence | Interpretation | Limit |
|---|---|---|
| SYN from A to B | observed initiation attempt | could be retried/aborted |
| SYN+ACK B to A | responder acknowledges | final ACK needed for full handshake |
| final matching ACK | ordinary establishment observed | missing capture can obscure |
| DNS response from B | B answers this query | not necessarily authoritative |
| HTTP request and response | observed application exchange | proxy/cache can mediate |
| Server header | software claim | verify inventory/logs |

Troubleshoot: confirm `ls -lh`, permissions, capture format and tool version; disable numeric translation, inspect unfiltered file, verify correct filter language and grouping, check truncation and timestamp timezone. A no-match after filtering is not proof the activity did not occur. To check original integrity after analysis run `sha256sum -- capture.pcap` and compare to your initial recorded value. Store derived exports separately. Use the [lab evidence checklist](Lab-Evidence.md) with actual output. Optional practice is entirely offline, original and separate from Academy assessment.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
