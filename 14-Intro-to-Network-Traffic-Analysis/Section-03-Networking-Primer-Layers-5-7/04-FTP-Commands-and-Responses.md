# FTP commands and reply interpretation

[Class index](README.md)

Control commands are text lines terminated with CRLF. FTP reply status codes show server state: 1xx preliminary, 2xx completion, 3xx intermediate, 4xx transient failure, 5xx permanent failure. Exact messages vary.

| Command | Example using artificial data | Interpretation |
|---|---|---|
| USER | USER fixture-demo | Account identifier (not a password) |
| PASS | PASS fixture-not-a-secret | Fictional marker only; plain FTP exposes it |
| PORT | PORT 192,0,2,10,195,81 | Active client endpoint, port 50001 |
| PASV | PASV | Request server data listener |
| LIST | LIST | Directory listing via separate data channel |
| CWD | CWD /demo | Change working directory |
| PWD | PWD | Current path |
| SIZE | SIZE public.txt | Query transfer-size octets per RFC 3659; mode can affect size |
| RETR | RETR public.txt | Request transfer of file over data channel |
| QUIT | QUIT | Finish control session |

Synthetic conversation: 220 ready; USER, 331 credential required; PASS, 230 logged in; PWD, 257 path; CWD, 250 okay; SIZE, 213 length; PASV, 227 endpoint; RETR, 150 opening data; data stream; 226 complete; QUIT, 221 goodbye. A 530 indicates not logged in, 550 commonly unavailable file or denied action; distinguish server text/code from reason and authorization. Never extract or disclose real username/password from packet captures. Plaintext evidence is sensitive; restrict scope and retention.

Optional: filter `ftp.request.command == "PASV"` and `ftp.response.code == 227` in synthetic capture. Use source/destination and timestamp to match the data flow. Confirm actual control and data payloads from fixture; do not equate presence of RETR with successful transfer until response and data context support it.

References: [RFC 959](https://www.rfc-editor.org/rfc/rfc959), [RFC 3659](https://www.rfc-editor.org/rfc/rfc3659), [Wireshark FTP fields](https://www.wireshark.org/docs/dfref/f/ftp.html).
