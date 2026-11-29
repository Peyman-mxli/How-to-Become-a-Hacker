# Corrected common service identifiers

| Service | Full name | Actual conventional identifier | Function / correction | Defense |
|---|---|---|---|---|
| Telnet | Telnet remote terminal | TCP 23 | Remote terminal; plaintext | SSH instead |
| SSH | Secure Shell | TCP 22 | Authenticated encrypted remote administration | Verify host keys; restrict access |
| SNMP | Simple Network Management Protocol | UDP 161,162 | Management queries and notifications | SNMPv3 authPriv |
| HTTP | Hypertext Transfer Protocol | TCP 80 | Web request/response | HTTPS |
| HTTPS | HTTP Secure | TCP 443; UDP 443 HTTP/3 | HTTP protected by TLS or QUIC | Validate certificates |
| DNS | Domain Name System | UDP/TCP 53 | Name resolution | TCP also used for ordinary queries; restrict recursion; DNSSEC validates data |
| FTP | File Transfer Protocol | TCP 21; 20 classic active data | File transfer; passive data ports negotiated | SFTP or FTPS |
| TFTP | Trivial File Transfer Protocol | UDP 69 initial request | Simple file transfer; subsequent transfer IDs/ports | Restrict to approved provisioning; no built-in auth |
| NTP | Network Time Protocol | UDP 123 | Clock synchronization | Approved peers; NTS where supported |
| SMTP | Simple Mail Transfer Protocol | TCP 25; 587; 465 | Relay; submission; implicit TLS submission | TLS and restricted relay |
| POP3 | Post Office Protocol version 3 | TCP 110; 995 TLS | Mailbox retrieval | TLS |
| IMAP | Internet Message Access Protocol | TCP 143; 993 TLS | Mailbox access/synchronization | TLS |
| SMB | Server Message Block | TCP 445; legacy TCP 139 | File and printer sharing | SMB3, signing/encryption, disable SMB1 |
| NFS | Network File System | TCP 2049 common; RPC 111 for older services | Remote filesystem; older versions may use UDP and other RPC ports | Restrict exports, Kerberos as appropriate |
| BOOTP | Bootstrap Protocol | UDP 67 server, 68 client | Legacy boot configuration | Approved provisioning |
| Kerberos | Kerberos | TCP/UDP 88 | Ticket-based authentication; services enforce authorization | Protect KDC, clocks and keys |
| LDAP | Lightweight Directory Access Protocol | TCP 389; 636 implicit TLS | Directory access; UDP 389 CLDAP is distinct | TLS/appropriate signing, restrict binds |
| RADIUS | Remote Authentication Dial-In User Service | UDP 1812,1813 | AAA authentication and accounting; TCP/TLS variants exist | Protect shared secrets and transport |
| DHCP | Dynamic Host Configuration Protocol | UDP 67 server,68 client; v6 547/546 | Dynamic configuration | DHCP snooping, approved servers |
| RDP / TS | Remote Desktop Protocol / Terminal Services | TCP/UDP 3389 | Remote desktop; Terminal Services historical name | NLA, MFA through approved gateway, restrict exposure |
| NNTP | Network News Transfer Protocol | TCP 119; 563 TLS | Newsgroups | TLS |
| RPC | Remote Procedure Call | TCP/UDP 135 MS endpoint mapper; TCP/UDP 111 ONC rpcbind | Remote procedure invocation; dynamic endpoints; 137-139 NetBIOS services, not general RPC | Restrict endpoints |
| Ident | Identification Protocol | TCP 113 | Identification response for TCP connection | Untrusted information; disable if unnecessary |
| ICMP | Internet Control Message Protocol | IP 1; ICMPv6 IP 58 | Control and error messages; types/codes, no ports | Permit necessary control traffic |
| IGMP | Internet Group Management Protocol | IP 2 | IPv4 multicast membership; no ports | Multicast policy and snooping |
| oracle-tns | Oracle database listener | TCP 1521 common; 1526 alternative in source | Oracle listener; configurable | Private database, authentication/TLS |
| ingreslock | Ingres Lock | TCP 1524 registered service name | Historical Ingres lock service name; port alone does not prove backdoor | Verify actual service against inventory |
| http-proxy / Squid | Squid Web Proxy | TCP 3128 common | Forward/caching HTTP proxy; configuration may differ | Restrict access; logging |
| SCP | Secure Copy | TCP 22 via SSH | Secure copy; modern OpenSSH scp often uses SFTP internally | Verify host keys; restrict credentials |
| SIP | Session Initiation Protocol | TCP/UDP 5060; TCP 5061 TLS common | Session signaling | Protect signaling and media separately |
| SOAP | Simple Object Access Protocol (historical expansion) | HTTP(S) commonly TCP 80/443 | XML messaging framework, not fixed port | Schema validation and application authorization |
| SSL | Secure Sockets Layer | No fixed port; TLS commonly TCP 443 | Obsolete SSL predecessor of TLS | Disable SSL; use modern TLS |
| TCPW | TCP Wrappers | No listening port | TCP Wrappers host access control library, not Ident | Use supported firewall/service controls |
| ISAKMP / IKE | Internet Security Association and Key Management Protocol / Internet Key Exchange | UDP 500; 4500 NAT traversal | Security association/key negotiation; IKEv2 modern | Strong authentication and crypto |
| ms-sql-s | Microsoft SQL Server | TCP 1433 common | SQL Server database connections | Restrict network and authenticate |
| KINK | Kerberized Internet Negotiation of Keys | UDP 892 | Kerberized Internet Negotiation of Keys (RFC 4430) | Historical key management; approved modern alternatives |
| OSPF | Open Shortest Path First | IP 89 | Link-state routing, no TCP/UDP port | Restrict adjacency/authentication |
| PPTP | Point-to-Point Tunneling Protocol | TCP 1723 plus enhanced GRE IP 47 | Legacy VPN | Retire |
| REXEC | Remote Execution | TCP 512 | Legacy remote execution; cleartext credentials | SSH |
| RLOGIN | Remote Login | TCP 513 | Legacy remote login | SSH |
| X11 | X Window System version 11 | TCP 6000 + display number if enabled; local Unix sockets | Network graphical display; not normally UDP | Disable exposed TCP, approved authenticated access |
| DB2 | IBM Db2 relational database | TCP 50000 common historical/configurable | IBM Db2 database service, not generic RDBMS protocol | Private listener and TLS |
| RIP | Routing Information Protocol | UDP 520; RIPng 521 | Distance-vector routing | Restrict peers |
| MySQL | MySQL database | TCP 3306 | Database connections; not normally UDP | Private listener, TLS, least privilege |
| netbios-ns | NetBIOS Name Service | UDP 137 usual; TCP registered | NetBIOS name service; UDP 138 datagrams, TCP 139 sessions | Disable legacy services if unnecessary |
| ms-sql-m | Microsoft SQL Server Browser | UDP 1434 | SQL Server Browser | Restrict discovery exposure |
| UPnP | Universal Plug and Play | UDP 1900 SSDP; control via HTTP | Discovery is SSDP, not all UPnP traffic | Disable unnecessary WAN exposure |
| PGSQL | PostgreSQL database | TCP 5432 | PostgreSQL, not normally UDP | Private listener, TLS, least privilege |
| VNC | Virtual Network Computing | TCP 5900 + display commonly | Remote framebuffer, not normally UDP | Secure approved tunnel/authentication |
| SYSLOG | Syslog | UDP 514; TCP 601; TLS TCP 6514 | Log transport; UDP delivery not guaranteed | Authenticated TLS where supported |
| IRC | Internet Relay Chat | TCP 194 registered; TCP 6667/6697 common | Text chat; not normally UDP | TLS and access policy |
| OpenPGP | OpenPGP | No fixed port; HKP TCP 11371 common historical keyserver | Encryption/signature data formats; keyserver separate | Verify keys; protect private keys |
| IPsec | Internet Protocol Security | ESP IP 50; AH IP 51; IKE UDP 500/4500 | Network-layer protection; ESP may encrypt, AH does not | Modern proposals, peer authentication |
| XDMCP | X Display Manager Control Protocol | UDP 177 | X display manager control | Legacy; restrict/disable unneeded access |

Conventional identifiers are not guarantees. Registered ports may not reflect typical implementation. Use local socket inventory and approved offline capture; no scans. Distinguish transport ports from IP protocol IDs and application identifiers. [IANA ports](https://www.iana.org/assignments/service-names-port-numbers), [IANA IP protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml), [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [UDP RFC 768](https://www.rfc-editor.org/rfc/rfc768), [QUIC RFC 9000](https://www.rfc-editor.org/rfc/rfc9000), [ICMP RFC 792](https://www.rfc-editor.org/rfc/rfc792), [ICMPv6 RFC 4443](https://www.rfc-editor.org/rfc/rfc4443), [Source Quench RFC 6633](https://www.rfc-editor.org/rfc/rfc6633), [SIP RFC 3261](https://www.rfc-editor.org/rfc/rfc3261), [RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550), [SRTP RFC 3711](https://www.rfc-editor.org/rfc/rfc3711), [IKEv2 RFC 7296](https://www.rfc-editor.org/rfc/rfc7296), [KINK RFC 4430](https://www.rfc-editor.org/rfc/rfc4430), [Linux traceroute manual](https://man7.org/linux/man-pages/man8/traceroute.8.html).