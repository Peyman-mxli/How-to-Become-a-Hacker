# Server identity, hex and ASCII inspection

[Classroom index](README.md)

## Task 7: look at the first established web conversation

```bash
tcpdump -nn -X -r capture.pcap 'tcp port 80'
tcpdump -nn -A -l -r capture.pcap 'tcp port 80' | grep -i -F 'Server:'
tshark -n -r capture.pcap -Y 'http.response' -T fields -e frame.number -e ip.src -e tcp.srcport -e http.response.code -e http.server
```
-X shows hex and ASCII bytes excluding link header, -A only ASCII after the summary, -l line-buffers text. grep -i -F matches a literal case-insensitive string without interpreting punctuation as regex. Text matching is per line and does not guarantee stream reassembly, header parsing or response attribution. TShark can decode the Server header and the actual response source. Use stream filtering to isolate the established conversation and identify the responding endpoint.

Original illustrative header:
```http
HTTP/1.1 200 OK
Server: TrainingHTTP/1.0
Content-Length: 2
```
The product string is deliberately fictional. It is a self-reported application banner: it may be omitted, customized, proxied or inaccurate. Even a genuine version string does not prove a vulnerability or actual deployment version. Verify with approved service inventory or host logs. An encrypted response will not expose the header without appropriate authorized decryption material. Only report information actually present in the file, state confidence, avoid publishing sensitive captured content.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
