# Command reference — Analysis in Practice

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Free tools and versions

Wireshark/TShark are free. On Ubuntu 24.04: `sudo apt update` updates package metadata; `sudo apt install tshark` installs the package (optional, uses admin access). In offline analysis, do not enable ordinary-user live capture if unnecessary. On Windows use the official Wireshark installer; Npcap is for capture, not required to inspect stored files. Verify installed version using `tshark -v` (version) and `tshark -G fields` (registered fields; large output). Package versions may differ; never modify a production sensor without authorization.

| Syntax | Explanation |
|---|---|
| `http.request.method == "GET"` | HTTP field, equality, literal method |
| `ftp-data` | Presence of FTP data dissector |
| `http.request.uri contains "training-note.txt"` | Substring match on decoded URI; original safe fictional filename |
| `ip.addr == 192.0.2.0/24 && (http || ftp || ftp-data)` | IPv4 subnet, AND, grouped OR protocols |
| `tcp.stream == 0` | Stream index local to this dissection; replace 0 with actual index |
| `http.response.code == 200` | Response status, not proof of completed download |

```bash
tshark -r sample.pcap -Y 'http.request.method == "GET"' -T fields -e frame.number -e frame.time_epoch -e ip.src -e ip.dst -e http.request.uri
```

- tshark: terminal protocol dissector.
- -r: read existing sample.pcap; substitute a known owned fixture.
- -Y: display filter; single quotes protect expression from shell interpretation.
- -T fields: output selected fields instead of default summaries.
- -e: repeated field selection: original frame number, seconds since epoch, source/destination IP and decoded URI. Missing fields may be empty, repeated fields may produce multiple values. Do not use real sensitive URIs in a public report.

Illustrative output (not measured): `8  1700000000.25  192.0.2.10  198.51.100.20  /training-note.txt`.

```bash
sha256sum sample.pcap
tcpdump -nn -r sample.pcap 'net 192.0.2.0/24 and tcp'
```

sha256sum computes a digest of the exact input bytes. In PowerShell, `Get-FileHash -LiteralPath .\sample.pcap -Algorithm SHA256` does the same: literal path avoids wildcard expansion; algorithm selects SHA-256. tcpdump -nn suppresses address/port name resolution; -r reads a saved file, and BPF net/and/tcp select a subnet and TCP. BPF does not decode HTTP method fields. Offline read requires file permission, not elevated live-capture privileges.

If packets are missing, inspect capture metadata, display filters, encrypted traffic, nonstandard protocol ports and sensor placement. Do not overwrite originals; use a separate output directory and preserve integrity. See [manual](https://www.wireshark.org/docs/man-pages/tshark.html), [HTTP fields](https://www.wireshark.org/docs/dfref/h/http.html) and [export documentation](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html).
