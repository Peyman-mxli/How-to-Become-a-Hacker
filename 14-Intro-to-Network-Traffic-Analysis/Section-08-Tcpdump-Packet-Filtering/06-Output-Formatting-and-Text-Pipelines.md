# Output formatting, name resolution and pipelines

[Classroom index](README.md)

The tcpdump output renderer is separate from raw saved bytes. Default name lookup may translate IPs into hostnames and service numbers into familiar names when mappings exist; it does not guarantee DNS records or prove an endpoint identity. `-nn` is the conventional cross-version option for numeric host and port display. Name lookup may introduce delays and additional network traffic on live systems. Offline analysis can use `-nn` to keep output deterministic.

```bash
tcpdump -nn -r mixed.pcap -v
tcpdump -nn -r mixed.pcap -e
tcpdump -nn -r mixed.pcap -X
tcpdump -nn -S -r mixed.pcap 'tcp'
tcpdump -nn -A -l -r mixed.pcap 'tcp or udp' | grep -F 'HELLO'
```
`-v` and repeated v request richer decoding; `-e` shows the link-layer header; `-X` shows hex plus ASCII excluding the link header; `-A` ASCII excludes the link header; `-q` simplifies output. These do not increase the bytes already present in a pcap. `-S` prints absolute TCP sequence values; relative numbers help follow streams, and TCP wire sequence numbers are unsigned 32-bit (0 to 4294967295). `-l` lower-case L enables line buffering (not uppercase `-L`, which lists link types). `|` connects decoded stdout to grep, and `-F` searches a literal string rather than a regular expression. Do not grep binary PCAP as if it were text.

The fixture includes an inert HELLO token. The last command may print its ASCII representation alongside nonprintable placeholders. Packet boundaries, encoding, encryption, compression and line breaks can hide text; a no-match is not proof of absence. Use authorized streams and avoid exposing secrets in exported logs. Modern encrypted traffic cannot be treated as plaintext; use metadata and approved endpoint logs instead. Preserve the original pcap and record the command and time.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
