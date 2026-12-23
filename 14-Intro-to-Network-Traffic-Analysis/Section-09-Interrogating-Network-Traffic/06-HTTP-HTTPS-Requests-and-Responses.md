# HTTP request and response analysis

[Classroom index](README.md)

## Task 6: narrow web traffic and identify request methods, pages and status

```bash
tcpdump -nn -r capture.pcap 'tcp and (port 80 or port 443)'
tcpdump -nn -A -r capture.pcap 'tcp port 80'
tshark -n -r capture.pcap -Y 'http.request' -T fields -e frame.number -e http.host -e http.request.method -e http.request.uri
tshark -n -r capture.pcap -Y 'http.request' -T fields -e http.request.method | sort | uniq -c | sort -nr
tshark -n -r capture.pcap -Y 'http.response' -T fields -e http.response.code | sort | uniq -c | sort -nr
```
tcpdump BPF selects transport candidates. -A renders bytes as ASCII but does not reassemble complete messages. TShark Wireshark display filters use dissector fields, not libpcap syntax. -Y selects decoded records; -T fields selects a field-oriented output, and -e requests each field. A packet might contain more than one message, so occurrence lists and reassembly behavior can affect counts; validate line and message semantics. A GET retrieves a representation; POST submits data for processing; HEAD asks for headers; HTTP status 200 represents successful handling under method semantics, 404 not found, 301/302 redirects, 500 server error. The training flow has GET /health, POST /report, responses 200 and 201; equal counts mean ties, not a single winner.

Encrypted HTTPS usually hides HTTP methods, paths, headers and status for a passive observer without authorized decryption material. TLS handshake and endpoint metadata may remain visible; SNI can be absent or encrypted. HTTP/2/3 have different dissector fields; QUIC uses UDP. Avoid asserting a service from the port or claiming all 443 traffic is HTTPS. Do not collect or publish passwords, cookies or sensitive payloads.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
