# Ncat reference

[Lesson](../06-Basic-Tools.md)

Ncat is Nmap's modern Netcat-style utility. Connect mode initiates TCP connections or sends UDP data; variants differ in flags. Supports TLS, relay/proxy features per official guide; TLS security requires correct peer verification/settings, not merely encryption. Use only approved endpoints. Source names nc/netcat/ncat but not identical. Read-only command -v ncat and ncat --help where installed. Official download https://nmap.org/download.html and https://nmap.org/ncat/guide/ ; no installation required today. On Windows Ncat is distributed with Nmap packages; use official installer if future exercise requires it, confirm version/help. If connection fails verify correct local service/address/port and network policy, not unrestricted scans. Prefer encrypted approved file transfer for sensitive information. No actual connection or file transfer. For UniTrack/ProTrack-MX use local connectivity/protocol diagnosis.
