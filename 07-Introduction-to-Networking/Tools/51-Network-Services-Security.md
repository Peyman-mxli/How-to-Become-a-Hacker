# Network Services Security

| Term | Full name | Function | Identifier | Defense | Example |
|---|---|---|---|---|---|
| SSH | Secure Shell | Encrypted remote login, command execution and secure channels; SFTP uses SSH. | TCP 22 | Verify host keys; use key authentication and least privilege. | Authorized Linux administration. |
| FTP | File Transfer Protocol | Separate control and data connections for transferring files. | TCP 21 control; TCP 20 classic active data; passive dynamic ports | Plain FTP lacks encryption; prefer SFTP or correctly configured FTPS. | Legacy file transfer inventory. |
| SMB | Server Message Block | Network file, printer and other resource sharing. | TCP 445 modern; TCP 139 legacy NetBIOS session | Disable SMB1; use supported SMB3 signing/encryption and restrict access. | Windows share. |
| NFS | Network File System | Remote filesystem access; versions differ in RPC and security. | TCP 2049 common NFSv4; older versions may use RPC 111 and additional ports | Restrict exports; use strong authentication such as Kerberos where appropriate. | Linux shared storage. |
| RSH | Remote Shell | Legacy remote command execution, distinct from SSH. | TCP 514 (shell) | No modern confidentiality or strong trust; retire in favor of SSH. | Legacy Unix service review. |
| SMTP | Simple Mail Transfer Protocol | Transfers mail between servers and submits outgoing mail; IMAP/POP retrieve mailbox messages. | TCP 25 relay; 587 submission; 465 implicit TLS submission | Use authenticated submission and TLS; restrict relay. | Application sends notification email. |
| NTP | Network Time Protocol | Synchronizes system clocks; essential for event correlation and certificate validity. | UDP 123 | Restrict permitted peers; use NTS where supported. | Consistent audit timestamps. |
| SNMP | Simple Network Management Protocol | Queries device management information and sends notifications. | UDP 161 queries; UDP 162 notifications common | Prefer SNMPv3 authPriv and least-privilege views. | Monitor switch interface counters. |
| TACACS | Terminal Access Controller Access-Control System | Historical family; modern TACACS+ centralizes network device administration AAA. | TCP 49 TACACS+; distinct from historical TACACS | Protect management path; RFC 8907 body obfuscation is not modern encryption. | Administrator login to router. |
| PGP | Pretty Good Privacy | Encryption and digital signature software family; OpenPGP specifies interoperable formats. | Data format/software; no fixed port | Verify keys, protect private keys and distinguish encryption from signatures. | Encrypt or sign a file. |
| VPN | Virtual Private Network | Private logical connectivity over shared infrastructure; encryption depends on technology. | No single protocol or port | Use approved authenticated encrypted VPN and least privilege. | HTB authorized VPN or office remote access. |
| IPsec | Internet Protocol Security | Network-layer security suite; ESP may provide confidentiality/integrity; AH does not encrypt. | ESP IP 50; AH IP 51 | Modern approved algorithms, authentication and key management. | Site-to-site tunnel. |
| PPTP | Point-to-Point Tunneling Protocol | Legacy PPP tunneling using TCP control and enhanced GRE; security historically weak. | TCP 1723 and IP protocol 47 | Retire; use approved modern VPN. | Legacy VPN inventory. |
| NAT | Network Address Translation | Translates network addresses; NAPT/PAT additionally translates ports for many-to-one sharing. | Mechanism; no fixed port | Not a substitute for firewall or authorization. | Home gateway shares public IPv4. |
| IKE | Internet Key Exchange | Authenticates peers and negotiates keys and security associations for IPsec. | UDP 500; UDP 4500 NAT traversal common | Prefer IKEv2 with strong peer authentication and approved proposals. | IPsec tunnel establishment. |
| GRE | Generic Routing Encapsulation | Encapsulates packets inside other packets; no inherent encryption or authentication. | IP protocol 47 (not TCP/UDP 47) | Protect with IPsec where confidentiality/authentication required. | Routed tunnel between approved sites. |

## Practical context

SSH protects remote login; SFTP is SSH file transfer, FTPS is FTP over TLS. SMB3 and NFSv4 have different identity and access mechanisms. SMTP submission is not mailbox retrieval. NTP supports reliable logs. SNMPv3 authPriv protects management data. VPN is not one protocol; GRE is not encryption. Inspect local listeners with ss -lntu (listening, numeric, TCP, UDP), Windows Get-NetTCPConnection -State Listen and Get-NetUDPEndpoint. Example 127.0.0.1:5000 is loopback only. Use ssh -V and curl --version to inspect installed tools. GnuPG offline version reference gpg --version. Official OpenSSH https://www.openssh.com/, GnuPG https://gnupg.org/download/, Samba https://www.samba.org/, Net-SNMP https://www.net-snmp.org/, strongSwan https://docs.strongswan.org/. Optional Ubuntu packages openssh-client, gnupg, curl, no installation today. Restrict management access, verify host keys, rotate credentials, review ACLs and transport security; no live tests. UniTrack uses authenticated HTTPS and notification mail relay; ProTrack-MX application permissions independent of transport.

## References

- https://www.iana.org/assignments/service-names-port-numbers
- https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
- https://www.rfc-editor.org/rfc/rfc4251
- https://www.rfc-editor.org/rfc/rfc959
- https://www.rfc-editor.org/rfc/rfc5321
- https://www.rfc-editor.org/rfc/rfc9110
- https://www.rfc-editor.org/rfc/rfc7868
- https://www.rfc-editor.org/rfc/rfc9568
- https://www.rfc-editor.org/rfc/rfc8907
- https://www.rfc-editor.org/rfc/rfc7296
- https://www.rfc-editor.org/rfc/rfc2784
- https://www.rfc-editor.org/rfc/rfc9580
- https://www.rfc-editor.org/rfc/rfc3986
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/mbsa-removal-and-guidance
- https://www.rfc-editor.org/rfc/rfc8915
- https://www.rfc-editor.org/rfc/rfc3748
- https://www.rfc-editor.org/rfc/rfc3261
- https://www.rfc-editor.org/rfc/rfc4301
- https://www.rfc-editor.org/rfc/rfc2637
- https://www.rfc-editor.org/rfc/rfc5905
- https://www.rfc-editor.org/rfc/rfc5531
- https://www.wireshark.org/docs/dfref/
