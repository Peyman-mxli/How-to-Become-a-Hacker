# Read and preserve the original capture

[Classroom index](README.md)

## Task 1: inspect a saved capture without a filter

Prerequisites: a Linux shell (Ubuntu/WSL2 or authorized HTB lab), tcpdump, original authorized lab ZIP and readable PCAP, optional TShark, private working directory. Obtain course files from your own authorized resources, not an unknown mirror. Do not extract unrelated material or overwrite original evidence. This classroom also includes a separate original fictional capture generator; it is not the Academy capture.

```bash
command -v tcpdump
ls -lh -- capture.pcap
file -- capture.pcap
sha256sum -- capture.pcap
tcpdump -nn -r capture.pcap -c 20
```
The filename here is an intentionally generic placeholder; substitute the actual file path. `command -v` finds the executable, `ls -lh` displays permissions and readable size, `file` identifies format, `sha256sum` provides a reproducible digest. `-nn` suppresses address/service name rendering, `-r` reads the file, and `-c 20` limits the initial sample but does not specify a packet filter. Omit -c if you require every record. Offline reading a file you can access normally needs no sudo. Record capture source, hash, analyzer/version, and date. Verify presence and exact name instead of assuming the lab ZIP has been extracted.

For the optional original fixture run `python3 generate_training_pcap.py training.pcap` in a private directory, then `python3 verify_training_pcap.py training.pcap`. The generator refuses overwrites and performs no network I/O. Do not confuse fictional observations with the course's real results. If a file is absent, ask learner to provide it or locate via the authorized download; do not substitute public answers for forensic proof.

## References

- [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [TCP protocol and fields](https://www.rfc-editor.org/rfc/rfc9293.html), [TCP display fields](https://www.wireshark.org/docs/dfref/t/tcp.html)
- [DNS protocol and records](https://www.rfc-editor.org/rfc/rfc1035.html), [DNS display fields](https://www.wireshark.org/docs/dfref/d/dns.html)
- [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)
