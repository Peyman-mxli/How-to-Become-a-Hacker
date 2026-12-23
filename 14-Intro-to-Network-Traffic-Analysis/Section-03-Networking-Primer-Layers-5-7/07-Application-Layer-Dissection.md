# Application-layer dissection and analytical limits

[Class index](README.md)

## Install only when needed

Check `command -v tshark`, `command -v tcpdump`, `python3 --version`, `openssl version`; optional free distro packages `sudo apt update` and `sudo apt install tshark tcpdump openssl` if necessary. Prefer official Wireshark downloads on Windows; offline file analysis requires no capture driver or elevated live capture privileges. Avoid changing capture permissions merely for theory. No learner-side installations are mandatory.

## Display filter workflow

Open artificial capture and inspect Packet List, Details and Bytes. Identify TCP streams using endpoints plus `tcp.stream` (stream index assigned by analyzer). Follow only the authorized synthetic stream. Use `http.request.method`, `http.response.code`, `ftp.request.command`, `ftp.response.code`, `tls.handshake.type`, `tls.record.content_type`, and `smb2` for actual permitted SMB captures; verify local field names for analyzer versions. Wireshark can Decode As when application runs on nonstandard port, but protocol evidence should support that selection. It cannot magically decrypt TLS or SMB encryption. An encrypted TLS 1.3 record with outer type 23 is not necessarily application content.

| Capture filter | Display filter | Limits |
|---|---|---|
| `tcp port 80` | `http` | HTTP may use other ports/versions; port isn't a decoded method |
| `tcp port 443` | `tls` | No HTTP plaintext without permitted secrets; QUIC uses UDP |
| `tcp port 21` | `ftp` | Misses dynamic data channels |
| `tcp port 445` | `smb2` | Encrypted SMB or QUIC may be opaque |

Use terminal `tshark -n -r web-ftp.pcap -Y http.request -T fields -e frame.number -e http.request.method -e http.request.uri`. `-n` disables name resolution; `-r` saved file; `-Y` display filter; `-T fields`, `-e` repeated selected fields. Use `tcpdump -nn -r web-ftp.pcap 'tcp port 21'` for BPF selection. No real network request. The synthetic fixture has simple ASCII HTTP and passive FTP control/data; the TLS fixture is separate; SMB events are structured text only. Output details depend on reassembly/dissectors, not tested by actual packet analyzer unless recorded.

Project example: investigate UniTrack proxy errors using response status, transport/time and sanitized app events. Do not expose authorization headers, cookies, passwords, student names or production capture. If needed, use authorized endpoint telemetry instead of decryption. Preserve evidence and capture limitations.

References: [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html), [Wireshark HTTP fields](https://www.wireshark.org/docs/dfref/h/http.html), [FTP fields](https://www.wireshark.org/docs/dfref/f/ftp.html), [TLS fields](https://www.wireshark.org/docs/dfref/t/tls.html), [SMB2 fields](https://www.wireshark.org/docs/dfref/s/smb2.html).
