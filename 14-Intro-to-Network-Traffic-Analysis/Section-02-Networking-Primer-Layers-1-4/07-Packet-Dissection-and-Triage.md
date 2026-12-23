# Layer-aware packet dissection and evidence

[Class index](README.md)

## Tool setup and safe offline scope

Use free Wireshark from [official download](https://www.wireshark.org/download.html) or optional Ubuntu packages. Check `command -v tshark`, `command -v tcpdump` and their versions first. If absent and needed, `sudo apt update` refreshes repository metadata; `sudo apt install tshark tcpdump` installs from configured trusted repositories. Offline reading does not need capture privileges; do not alter non-root capture settings for this lesson. Windows installer includes Npcap for live capture when authorized; ordinary GUI file reading does not need a live driver. WSL2 may observe virtual interfaces only; do not change networking mode.

Wireshark Packet List summarizes rows, Packet Details expands the decoded layers, Packet Bytes shows underlying bytes. Frame record may show timestamp, capture length and link type as metadata, not on-wire fields. Review IPv4 header length, IPv6 next header, UDP lengths and TCP data length. If packet bytes appear truncated, investigate snap length. TCP relative sequence numbers differ from raw fields; check preferences or select raw fields. For suspected malformed bytes, check capture truncation and checksum offload before asserting corruption.

### Console examples

```bash
tcpdump -nn -r layers-demo.pcap 'tcp'
tshark -n -r layers-demo.pcap -Y 'tcp' -T fields -e frame.number -e tcp.seq_raw -e tcp.ack_raw -e tcp.len
```

`-nn` suppresses name and port lookups in tcpdump; `-r` reads a saved file. The final tcpdump argument is BPF; TShark `-Y` is display syntax. `-T fields` selects field output; `-e` is repeatable and determines order. Compare SYN, ACK and FIN with the synthetic lifecycle table. The first SYN has no valid acknowledgement flag regardless of raw ACK field value. `tshark -G fields` lists field definitions; if installed version differs, verify field names before interpreting output.

## Defensive triage scenarios

| Observation | Possible explanation | Additional evidence |
|---|---|---|
| Many initial SYNs with few replies | Approved scans, connection failures, incomplete vantage point | Endpoint and firewall logs, capture direction |
| Duplicate ACK / retransmission hints | Loss, reordering, congestion, mirror limitations | Bidirectional capture and counters |
| Unknown EtherType or IPv6 extension | Normal encapsulation or unexpected traffic | Adapter configuration and decoder details |
| FIN absent | Capture ended before close, reset, half-close | Flow/endpoint logs and time window |
| HTTP-like plaintext on port 443 | Nonstandard service or decode issue | Destination configuration and TLS evidence |

For UniTrack/ProTrack-MX, correlate transport failures with sanitized application logs rather than exposing student data or credentials. A TCP handshake verifies a connection at transport level, not authenticated application success. No vulnerabilities asserted.

References: [Wireshark User Guide](https://www.wireshark.org/docs/wsug_html_chunked/), [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html), [Wireshark filter manual](https://www.wireshark.org/docs/man-pages/wireshark-filter.html).
