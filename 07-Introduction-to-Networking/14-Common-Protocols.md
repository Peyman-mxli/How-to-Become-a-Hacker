# Section 14 — Common Protocols

Source: learner-supplied HTB Academy Section 14, [official course](https://academy.hackthebox.com/course/preview/introduction-to-networking). Original explanation; explicit technical corrections. Source contains 42 TCP-table rows and 23 UDP-table rows, including duplicates and misclassifications; consolidated into 54 reference entries. No mandatory questions; +10 displayed, not confirmed earned.

## TCP and UDP fundamentals
Protocols standardize data formats, behavior and interoperability, often in RFCs (not all RFCs are standards). Layer 4 TCP (IP protocol 6) is a connection-oriented ordered byte stream with acknowledgments, retransmission, flow control and congestion control; UDP (IP protocol 17) is connectionless, message-oriented with no inherent ordering, retransmission, handshake or congestion control. TCP minimum header 20 bytes, UDP 8 bytes. Neither guarantees successful application processing or eventual delivery if connectivity fails. UDP is not universally faster. HTTP/1.1 and HTTP/2 typically use TCP; HTTP/3 uses QUIC over UDP, with reliability and security at QUIC layer. Streaming may use either transport, buffering and adaptive bitrate; do not infer the transport from a brand or content type.
```mermaid
sequenceDiagram
 C->>S: SYN seq 1000
 S-->>C: SYN-ACK seq 5000 ack 1001
 C->>S: ACK seq 1001 ack 5001
 Note over C,S: Established
 C->>S: 100 bytes seq 1001
 S-->>C: ACK 1101
```
SYN consumes one sequence number. ACK is next expected byte. Example 100 bytes beginning at 1001 -> next expected 1101; not an application acknowledgment. SYN synchronizes sequence, ACK validates acknowledgment field, FIN ends one sending direction (consumes sequence), RST resets, PSH requests prompt delivery, URG marks urgent pointer, ECE/CWR signal ECN. TCP streams do not preserve application message boundaries; applications frame messages. Source ports often ephemeral, destination conventional service ports. TCP graceful close often FIN/ACK in each direction; can combine ACK/FIN. UDP datagrams preserve message boundaries; one lost datagram does not trigger inherent UDP retry. UDP header fields source/destination port, length, checksum (2 bytes each); checksum generally mandatory for IPv6, optional for IPv4. TCP 20-byte header includes ports, sequence/ack, data offset, flags, window, checksum, urgent pointer; options may extend. For 100 bytes application data with IPv4 20-byte header and no options, TCP IP packet 140 bytes vs UDP 128 bytes; Ethernet framing additional. Not a speed benchmark.
```mermaid
flowchart LR
 A[Application] --> T[TCP reliable byte stream]
 A --> U[UDP datagrams]
 U --> Q[QUIC adds reliable streams and security]
 T --> I[IP]
 U --> I
```

## Corrected service reference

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

Source TCP-table labels: Telnet, SSH, SNMP, HTTP, HTTPS, DNS, FTP, TFTP, NTP, SMTP, POP3, IMAP, SMB, NFS, BOOTP, Kerberos, LDAP, RADIUS, DHCP, RDP, NNTP, RPC, Ident, ICMP, IGMP, oracle-tns, ingreslock, http-proxy, SCP, SIP, SOAP, SSL, TCPW, ISAKMP, ms-sql-s, KINK, OSPF, PPTP, REXEC, RLOGIN, X11, DB2. Source UDP-table labels: DNS, TFTP, NTP, SNMP, RIP, IKE, BOOTP, DHCP, TELNET, MySQL, TS, netbios-ns, ms-sql-m, UPnP, PGSQL, VNC, X11, SYSLOG, IRC, OpenPGP, IPsec, IKE, XDMCP (IKE appears twice). RDP/TS, ISAKMP/IKE, http-proxy/Squid combined. Ports are conventional, not proof of live service. Registry assignments alone do not establish ordinary implementation transport. Important source corrections: TFTP/NTP/SNMP/BOOTP/DHCP/RADIUS/IKE/KINK generally UDP; Telnet/MySQL/PostgreSQL/VNC/X11/IRC generally TCP; ICMP/IGMP/OSPF IP protocol numbers not ports; OpenPGP is not a port-based protocol, 11371 is HKP not IKE; TCP Wrappers not TCP 113; IPsec ESP/AH distinct from IKE; RPC 137-139 NetBIOS, not generic RPC; SSL obsolete, TLS not a fixed-port protocol; Oracle/Db2 configurable; ingreslock registration not evidence of backdoor. SIP signaling vs media. 

## ICMP and TTL
ICMPv4 IP protocol 1; ICMPv6 next header 58. IGMP is IP protocol 2. ICMP type and code are each 8-bit values, not TCP/UDP ports. ICMP reports errors and informational messages; not all errors produce a response. Echo request/reply measures reachability and round-trip time (RTT), not application health. A firewall may drop echo. ICMPv6 additionally supports essential neighbor discovery and path MTU discovery.
| Message | IPv4 type | IPv6 type / comment |
|---|---:|---|
| Echo request | 8 | 128 |
| Echo reply | 0 | 129 |
| Destination unreachable | 3 | 1 |
| Time exceeded | 11 | 3 |
| Redirect | 5 | 137 |
| Parameter problem | 12 | 4 |
| Timestamp request/reply | 13/14 | historical IPv4 |
| Address mask request/reply | 17/18 | deprecated RFC 6918 |
| Source quench | 4 | deprecated RFC 6633; do not use |
| Packet too big | type 3 code 4 fragmentation needed | 2 |
TTL (8-bit IPv4 header field, NOT ICMP header) or IPv6 Hop Limit decrements at each forwarding router. If exhausted, packet discarded; normally ICMP Time Exceeded returned subject to policy. Original illustrative path with TTL=3, R1 forwards TTL=2, R2 forwards TTL=1, R3 discards; reply itself is separately routed. TTL not wall-clock latency. With initial TTL 10 and 5 forwarding hops, remaining 5. Received TTL 122 could indicate initial 128 and six forwarding hops; common initial Windows 128, Linux/macOS 64, some network devices/older Solaris 255; configurable, not reliable OS fingerprint. Return-path TTL measures reply path, not necessarily outgoing path.
```mermaid
flowchart LR
 S[Sender TTL 3] --> R1[R1 TTL 2]
 R1 --> R2[R2 TTL 1]
 R2 --> R3[R3 discards]
 R3 -. ICMP Time Exceeded .-> S
```
Windows tracert generally uses ICMP echo, Linux traceroute traditionally UDP probes, supports ICMP -I and TCP -T. Increasing probe TTL elicits hop responses; timeouts, asymmetric routes, load balancing and ICMP rate limits mean incomplete/multiple paths. No live tracing needed. 

## VoIP and SIP
VoIP carries voice/multimedia over IP; applications may use proprietary protocols or WebRTC, not all SIP. SIP signaling commonly TCP/UDP 5060, TLS TCP 5061; H.323 H.225 call signaling TCP 1720, additional channels; media commonly RTP (SRTP protects media), dynamically negotiated. SIP user agent (UA), registrar, proxy, session description (SDP) negotiate media. INVITE initiates/modifies session; ACK acknowledges final INVITE response (not receipt of request); BYE terminates established dialog; CANCEL cancels pending request (not established call); REGISTER registers contacts; OPTIONS asks capabilities, may test availability. Registration optional to call flow. Illustrative final response 200 OK, provisional 180 Ringing, 100 Trying; 487 Request Terminated often after CANCEL; 401/407 authentication challenges not proof of user existence. 
```mermaid
sequenceDiagram
 A->>B: INVITE
 B-->>A: 100 Trying
 B-->>A: 180 Ringing
 B-->>A: 200 OK
 A->>B: ACK
 A-->>B: RTP / SRTP media
 A->>B: BYE
 B-->>A: 200 OK
```
SIP information disclosure: OPTIONS intended for capability discovery; exposed responses may reveal supported methods, codecs, software or availability. Response differences are not definitive evidence of user accounts. Avoid unauthorized enumeration, guessing credentials or probing third-party services. Defense: restrict signaling/configuration service access, authenticate, rate-limit, minimize unnecessary metadata, segment voice network, protect SIP TLS and SRTP separately, monitor approved logs. Source mentions Cisco CUCM phone configuration SEPxxxx.cnf; actual file naming varies (e.g. SEP<MAC>.cnf.xml), can include model, firmware and network settings; not proof of exposure or credential contents. Protect provisioning and configurations, no retrieval of actual device files. 

## Local and offline examples
Windows PowerShell:
```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
ping -n 4 127.0.0.1
Test-NetConnection -ComputerName 127.0.0.1 -Port 5000
```
Last command tests local UniTrack development service only if running; TcpTestSucceeded True indicates TCP handshake, not successful HTTP authorization. -n 4 sends four echo requests on Windows. Ubuntu WSL:
```bash
ss -lntu
ping -c 4 127.0.0.1
curl -I http://127.0.0.1:5000/
```
-l listening -n numeric -t TCP -u UDP; ping -c count; curl -I sends HEAD, response depends on application. WSL loopback may not be Windows host. Illustrative output: Reply from 127.0.0.1: bytes=32 time<1ms TTL=128 (not observed). Offline capture filters tcp, udp, tcp.flags.syn == 1 && tcp.flags.ack == 0, icmp, icmp.type == 11, icmpv6, sip, rtp, dns, quic. TShark -r example.pcapng -Y "icmp" -n reads existing approved file; no file provided. Free Wireshark https://www.wireshark.org/download.html, curl https://curl.se/, iproute2, OpenSSH https://www.openssh.com/, Asterisk https://www.asterisk.org/ (VoIP software; no deployment), Linux traceroute https://man7.org/linux/man-pages/man8/traceroute.8.html. Optional Ubuntu apt install traceroute tshark only if needed; no installation. 
Python offline example:
```python
import socket
print(socket.IPPROTO_TCP, socket.IPPROTO_UDP, socket.IPPROTO_ICMP)
initial, received = 128, 122
print(initial - received)
```
Expected 6 17 1, then 6. Constants are protocol numbers, not ports. Hop count conditional on assumed initial TTL. No traffic transmitted.
## Project application
UniTrack HTTPS API over TCP 443 (or HTTP/3 if configured), local Flask TCP 5000, SMTP submission/TLS for notifications, NTP for timestamp consistency, private database network, MFA/role checks independent of port. ProTrack-MX HTTPS and Supabase RLS, realtime connections depend on implementation; no confirmed VoIP/SIP deployment. Apply service-specific firewall rules for both IP families; keep needed ICMP, do not infer exposure from conventional port. All examples fictional or local; no actual tests.

## Visual and interactive resources
![Section 14 visual atlas](Assets/14-Common-Protocols-Visual-Atlas.svg)
[Atlas](Assets/14-Common-Protocols-Visual-Atlas.svg) — eight original panels. [Offline companion](Assets/14-Common-Protocols-Interactive.html) — searchable service reference, TCP handshake, TTL simulator, SIP call sequence (four interactive views). Download HTML and open locally. No network requests. Original recreations, not pixel-identical chat exports.

## Technical guides
- [TCP and UDP](Tools/55-TCP-UDP-Transport.md)
- [Service identifiers](Tools/56-Common-Service-Identifiers.md)
- [ICMP and TTL](Tools/57-ICMP-TTL-Traceroute.md)
- [VoIP and SIP](Tools/58-VoIP-SIP.md)

## References
[IANA ports](https://www.iana.org/assignments/service-names-port-numbers), [IANA IP protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml), [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [UDP RFC 768](https://www.rfc-editor.org/rfc/rfc768), [QUIC RFC 9000](https://www.rfc-editor.org/rfc/rfc9000), [ICMP RFC 792](https://www.rfc-editor.org/rfc/rfc792), [ICMPv6 RFC 4443](https://www.rfc-editor.org/rfc/rfc4443), [Source Quench RFC 6633](https://www.rfc-editor.org/rfc/rfc6633), [SIP RFC 3261](https://www.rfc-editor.org/rfc/rfc3261), [RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550), [SRTP RFC 3711](https://www.rfc-editor.org/rfc/rfc3711), [IKEv2 RFC 7296](https://www.rfc-editor.org/rfc/rfc7296), [KINK RFC 4430](https://www.rfc-editor.org/rfc/rfc4430), [Linux traceroute manual](https://man7.org/linux/man-pages/man8/traceroute.8.html).

## Checkpoint
Supplied lesson fully documented; no mandatory questions; no install, capture, active enumeration or network operation. Await Mark Complete & Next and Section 15. Platform completion not verified.
