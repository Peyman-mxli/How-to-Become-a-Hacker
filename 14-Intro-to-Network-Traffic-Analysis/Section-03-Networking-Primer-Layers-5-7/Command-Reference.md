# Command and filter reference — Section 03

[Class index](README.md)

| Command | Explanation |
|---|---|
| `python3 --version` | installed interpreter version |
| `openssl version` | CLI/OpenSSL build version |
| `curl --version` | supported schemes/features, no network |
| `python3 make-application-fixtures.py demo-output` | create new output folder and offline synthetic artifacts |
| `python3 make-application-fixtures.py tls-output --tls` | additionally produce genuine in-memory TLS bytes in synthetic capture |
| `python3 summarize-smb.py demo-output/smb-events.jsonl` | summarize fictional event data from file |
| `tcpdump -nn -r demo-output/web-ftp.pcap 'tcp port 21'` | numeric endpoints, saved file, BPF on control port |
| `tshark -n -r demo-output/web-ftp.pcap -Y 'http.request' -T fields -e http.request.method -e http.request.uri` | decode filtered records and select fields |
| `tshark -r tls-output/tls-demo.pcap -Y 'tls.handshake.type == 1'` | filter visible ClientHello |
| `Get-SmbConnection` | inspect existing local SMB client connections |
| `Get-SmbMapping` | current local SMB mappings |
| `Get-SmbShare` | local configured shares where authorized |

## Protocol analysis filters

| Wireshark display filter | Meaning |
|---|---|
| `http.request.method == "GET"` | decoded GET requests |
| `http.response.code == 200` | decoded HTTP success status |
| `tls.handshake.type == 1` | visible ClientHello |
| `tls.record.content_type == 23` | visible outer record content type application data (may wrap protected handshakes in TLS 1.3) |
| `ftp.request.command == "PASV"` | passive request |
| `ftp.response.code == 227` | passive endpoint response |
| `tcp.port == 50000` | fixture negotiated data port, not universal |
| `smb2` | decoded SMB2/3 records (only separate authorized real capture; fixture has JSONL instead) |
| `tcp.port == 445` | conventional direct SMB TCP endpoint |

BPF equivalents for port selection: `tcp port 80`, `tcp port 443`, `tcp port 21`, `tcp port 445`. Quoted expressions passed as single shell arguments. Do not use capture filters as a substitute for decoded protocol fields.

Optional local HTTP exercise (only if you choose): create an empty directory with a synthetic index.html; from it run `python3 -m http.server 8000 --bind 127.0.0.1` in a separate terminal. `-m` executes standard-library module, `8000` listening port, `--bind` restricts listener to loopback. Use `curl -i http://127.0.0.1:8000/index.html` to include headers, `curl -I http://127.0.0.1:8000/index.html` to send HEAD, and stop with Ctrl+C. Do not serve private files or bind 0.0.0.0. This optional exercise is not part of mandatory assessment or executed by the learner.

Reference: [curl manual](https://curl.se/docs/manpage.html), [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html), [Python http.server](https://docs.python.org/3/library/http.server.html).
