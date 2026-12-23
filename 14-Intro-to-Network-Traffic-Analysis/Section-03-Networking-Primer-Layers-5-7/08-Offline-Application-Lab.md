# Optional offline application protocol lab

[Class index](README.md)

Generate original local learning data using Python 3 standard library. No network connections, no real service or credentials. For TLS 1.3, an optional OpenSSL CLI with `req -addext` support and Python linked to TLS 1.3-capable OpenSSL are needed. The synthetic stream uses documentation IPs and fictional credential marker only. Do not publish real packet captures.

1. Obtain `make-application-fixtures.py`. In an empty directory run `python3 make-application-fixtures.py demo-output` (Windows: `py -3 make-application-fixtures.py demo-output`). Directory must not already exist. Creates deterministic `web-ftp.pcap` and `smb-events.jsonl`.
2. Optional TLS: instead select another nonexistent directory, `python3 make-application-fixtures.py tls-output --tls`. In addition to cleartext trace/log, generates `tls-demo.pcap` using TLS 1.3 MemoryBIO and an ephemeral certificate. Captured TLS bytes are genuine, Ethernet/TCP encapsulation synthetic; cryptographic randomness makes file nondeterministic. No private key persists.
3. Hash files using `sha256sum demo-output/web-ftp.pcap` (PowerShell `Get-FileHash -Algorithm SHA256 .\demo-output\web-ftp.pcap`). Integrity after generation is not evidence of real network activity.
4. Open cleartext PCAP in Wireshark; filter `http.request`, inspect fictional GET /health and 200 OK. Select `ftp`: control sequence includes commands and replies, including artificial PASS marker; observe 227 response and match TCP port 50000 data channel. Compare with `tcp.port == 21` selection. Inspect only synthetic payload.
5. Open TLS PCAP if generated; try `tls.handshake.type == 1` for ClientHello and `tls.handshake.type == 2` for ServerHello; protected record outer type 23 may include handshake/application/alert. No session secrets supplied. Confirm absence of clear request marker in ciphertext trace while script endpoint validates request/response via authorized local decryption. TCP segments may contain several TLS records or part of one.
6. Run `python3 summarize-smb.py demo-output/smb-events.jsonl`. Fictional events show one isolated failure and a burst of four on another source. Counts are observations, not an accusation; look for context and possible benign stale credential.
7. Recalculate hash after analysis; optional remove only newly generated demo directory after checking path and content. Do not copy lab certificate/private key to system trust store.

## Self-checks

- Is every 443 packet encrypted HTTP payload? No; handshake, TCP ACKs, alternative protocol and encrypted handshake records exist.
- Why can a passive FTP data stream evade a port-21-only capture? It uses negotiated server data port.
- Does 445 prove successful authentication? No, examine available SMB state and audit logs.
- Which HTTP method returns metadata only? HEAD, without response content.
- Should a burst of login failures be marked confirmed malicious? No; correlate context.

Troubleshooting: check working directory and existing output; choose a new directory, never overwrite evidence. If OpenSSL unavailable, skip optional TLS and use diagram; no paid resource. If filters do not match, verify dissector and version. Actual Wireshark/TShark execution not implied by expected outcomes.

## Assistant-side verification

Python syntax and execution passed for clear and TLS modes; deterministic clear PCAP and JSONL matched between two runs. Clear fixture: 67 frames, 5445 bytes; SHA-256 `20c0548d439851404555e27f98683aa5fd6df8216cf998d46ab4f6b898d33a46`. JSONL SHA-256 `3cab59857d41e3226a6d47970ec645cf96df25bf3276cd61b3167b6d74028b72`. TLS test generated 27 synthetic frames (6226 bytes in that run; lengths may vary); authenticated in-memory TLS 1.3 setup, encrypted request/response and shutdown completed. Independent parser checked PCAP framing, IP/TCP checksums, sequence/ACK tracking, HTTP request/response, FTP endpoint and data contents, TLS record structure and absence of clear request/response markers in TLS stream. No persistent PEM found in output. Existing-folder refusal and fictional SMB summary counts passed. Simulated-DOM JavaScript tests and SVG XML validation passed; actual Wireshark/TShark/tcpdump and browser rendering not tested. No socket opened by fixture; no learner-side practice performed.
