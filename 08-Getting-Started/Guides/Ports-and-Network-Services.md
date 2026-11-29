# Ports and network services

[Lesson](../05-Common-Terms.md) | [IANA registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml). TCP and UDP distinct 16-bit spaces 0–65535; 0 reserved. System 0–1023, user 1024–49151, dynamic/private 49152–65535; OS ephemeral ranges differ. IP + port + protocol identify endpoint; five-tuple identifies flow. Port number convention not proof service, vulnerability or authorization.
| Port | Service | Transport | Full name | Meaning | Defense |
| --- | --- | --- | --- | --- | --- |
| 20/21 | FTP | TCP | File Transfer Protocol | Control normally 21; active data commonly 20; passive negotiates a data port. | Prefer approved encrypted alternative such as SFTP. |
| 22 | SSH | TCP | Secure Shell | Encrypted remote login, administration, secure file transfer. | Approved key authentication and restricted access. |
| 23 | Telnet | TCP | Telnet | Legacy normally unencrypted terminal. | Replace with SSH where possible. |
| 25 | SMTP | TCP | Simple Mail Transfer Protocol | Server-to-server mail transport. | Restrict relay and appropriate TLS policy. |
| 53 | DNS | TCP/UDP | Domain Name System | Name and record resolution. | Restrict recursion and protect infrastructure. |
| 80 | HTTP | TCP | Hypertext Transfer Protocol | Web requests/responses without transport encryption by default. | Prefer HTTPS for sensitive traffic. |
| 88 | Kerberos | TCP/UDP | Kerberos | Ticket-based authentication. | Protect credentials, time and keys. |
| 161 | SNMP | Usually UDP | Simple Network Management Protocol | Network monitoring and management; source lists TCP/UDP. | SNMPv3 security and restricted management. |
| 389 | LDAP | TCP/UDP | Lightweight Directory Access Protocol | Directory access; UDP in connectionless variants. | TLS and directory access controls. |
| 443 | HTTPS | TCP/UDP | HTTP over secure transport | HTTP/1.1 and HTTP/2 over TLS/TCP; HTTP/3 over QUIC/UDP. | Certificates, TLS and app authorization. |
| 445 | SMB | TCP | Server Message Block | File, printer and resource sharing. | Restrict exposure, patch, enforce permissions. |
| 3389 | RDP | TCP/UDP | Remote Desktop Protocol | Remote graphical desktop; source lists TCP. | Restrict access, patch, strong auth. |
| 3306 | MySQL | TCP | MySQL database protocol | Database connectivity. | Restrict access, least privilege. |
| 5432 | PostgreSQL | TCP | PostgreSQL protocol | Database connectivity. | Authentication and least privilege. |
| 8080 | HTTP alternative | TCP | Alternative web port | Common development/alternative web convention. | Verify actual service; avoid exposure. |
| Port | Service | Transport | Purpose |
| --- | --- | --- | --- |
| 67/68 | DHCP | UDP | Automatic IPv4 configuration |
| 110 | POP3 | TCP | Mail retrieval |
| 123 | NTP | Usually UDP | Time synchronization |
| 143 | IMAP | TCP | Mailbox access |
| 636 | LDAPS | TCP | LDAP protected by TLS |
| 993 | IMAPS | TCP | IMAP protected by TLS |
Source provides FTP20/21, SSH22, Telnet23, SMTP25, HTTP80, SNMP161 TCP/UDP, LDAP389 TCP/UDP, HTTPS443 TCP, SMB445, RDP3389 TCP; modern QUIC HTTP/3 UDP443 and RDP UDP noted; SNMP normally UDP. FTP active data commonly 20, passive negotiates. Additional 53 DNS, 88 Kerberos and other common references above.
```bash
ss -lnt
ss -lnu
ss -lntup
```
```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint

Get-NetTCPConnection -State Listen |
    Select-Object LocalAddress, LocalPort, OwningProcess
```
ss options -l listen/receive-ready, -n numeric, -t TCP, -u UDP, -p process; Windows -State Listen, LocalAddress/LocalPort/OwningProcess. Loopback 127.0.0.1:5000 vs all IPv4 0.0.0.0:8080; firewall and routes determine reachability. Read-only local inspection, no scanning. If PID absent check permissions; do not expose a service just to test it. [Offline service lookup](../Assets/05-Common-Terms-Interactive.html). For Flask/Supabase development restrict listening services and avoid exposing real records.