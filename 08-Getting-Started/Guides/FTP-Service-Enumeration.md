# FTP service enumeration

[Lesson](../07-Service-Scanning.md)

FTP TCP21 control, separate data connection (active server initiates, passive client connects to advertised endpoint); FTP client -p requests passive in source, options vary. FTP vs SFTP: SFTP separate SSH-based protocol; ordinary FTP plaintext. Banner 220 (vsFTPd 3.0.3) historical; previous Netcat guide [Netcat](Netcat-and-Banner-Grabbing.md). -n numeric/no name resolution, -v verbose. Nmap source ftp-anon and ftp-syst checks; anonymous login allowed, pub accessible, historical file revealed credentials (redacted, no reuse). Anonymous publishing can be legitimate; sensitive content and excessive permissions are risks. 
| Interactive command | Meaning |
| --- | --- |
| ls | List remote directory |
| cd pub | Change remote directory |
| get filename | Retrieve authorized file |
| pwd | Remote working directory |
| exit | Close session |
| Code | Meaning |
| --- | --- |
| 220 | Service ready |
| 230 | Login successful |
| 227 | Passive mode |
| 150 | Preparing data transfer |
| 226 | Transfer complete |
| 250 | Requested file action completed |
| 221 | Closing control connection |
Historical 227 tuple (10,129,42,253,158,60) means host + high and low port bytes, 158*256+60=40508; example only. Listing permissions drwxr-xr-x, file -rw-r--r--, owner/group ftp, source 18-byte file; 150 opens data connection, 226 complete. FTP session timeout 300s in historical STAT, plaintext control/data. Do not publish passwords or confidential evidence. [RFC 959](https://www.rfc-editor.org/rfc/rfc959). Use encrypted approved SFTP for real sensitive file transfer. No FTP exercise required; no actual login or download. For UniTrack/ProTrack-MX public folders must not contain credentials.
