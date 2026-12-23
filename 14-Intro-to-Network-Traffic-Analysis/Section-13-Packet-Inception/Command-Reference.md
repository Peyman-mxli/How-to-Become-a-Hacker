# Packet inception command and display-filter reference

[Classroom](README.md)

| Filter | Purpose / syntax |
|---|---|
| `http` | Decoded HTTP protocol exists; not all TCP 80 frames. |
| `tcp.port == 80` | TCP source or destination port equals 80. |
| `http.request.method == "GET"` | Exact request method comparison. |
| `http.request.method == "POST"` | Requests submitting content; not necessarily login. |
| `http.response.code == 200` | Successful HTTP status, not TCP ACK. |
| `http.content_type contains "image/"` | Advertised media type contains string; not proof file type. |
| `frame contains "JFIF"` | Packet-local byte substring; not a full image detector. |
| `http.server` | Server response header field exists; claim, not verified software inventory. |
| `ip.addr == 192.0.2.10 && ip.addr == 192.0.2.20` | Both addresses must be represented in packet; fixture only. |
| `ip.src == 192.0.2.10 && tcp` | Client-originated TCP frames, regardless of port. |
| `tcp.stream eq 0` | Capture-local conversation index. |
| `ftp.request.command == "RETR"` | Decoded FTP download command, not proof data complete. |
| `ftp-data` | Decoded data channel; active/passive port may vary. |

```bash
tshark -r image-demo/image-training.pcap -q -z conv,tcp
tshark -r image-demo/image-training.pcap -Y 'http.request' -T fields -e frame.number -e http.request.method -e http.request.uri
tshark -r image-demo/image-training.pcap -Y 'http.response.code == 200' -T fields -e frame.number -e http.content_type -e http.server
sha256sum image-demo/image-training.pcap
file image-demo/training-grid.jpg
command -v xfreerdp3
```

tshark = command-line analyzer; -r reads file; -q suppresses ordinary packet list; -z conv,tcp requests TCP conversation statistics; -Y means display filter; -T fields outputs named fields; -e repeats for each selected field. Shell quotes preserve the expression. sha256sum identifies bytes; file examines recognizable magic/type; command -v checks executable lookup. Windows: `Get-FileHash -Algorithm SHA256 .\image-demo\image-training.pcap` and `(Get-Item .\image-demo\training-grid.jpg).Length`. FreeRDP /v specifies assigned host and /u specifies user; check installed help and enter password privately, not in public logs. No need for administrator on offline analysis. Display filters differ from BPF capture syntax; use authorized scope. 

## References

- [Wireshark capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Wireshark display filter manual](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Export objects](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html)
- [FTP protocol and dynamic ports](https://wiki.wireshark.org/FTP)
- [JFIF format specification](https://www.w3.org/Graphics/JPEG/jfif.pdf)
- [PNG specification](https://www.w3.org/TR/png-3/)
- [HTTP semantics RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
- [NIST incident response recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
