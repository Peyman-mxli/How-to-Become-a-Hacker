# High-Priority Cybersecurity Ports and Essential Windows Networking Commands

**Priority: Essential | Module 11, Section 19 | Supplemental field reference | December 11, 2026**

[Section 19 lesson](../19-Networking-Management-from-the-CLI.md) · [Networking command reference](../Tools/19-Networking-Commands.md) · [Module index](../README.md)

This independent study supplement expands the learner's requested eleven core ports into an operational reference for help-desk support, Windows administration, SOC investigations and authorized lab practice. Learn what a service does, how to inspect evidence and what a result does NOT prove. Commands assume Windows PowerShell 5.1 on a Windows 11 host unless otherwise specified. Read-only examples use localhost or the reserved documentation hostname example.com; substitute only an explicitly authorized endpoint. No network commands were executed when creating this reference.

## 1. Networking fundamentals to memorize

An IP address identifies an interface at the network layer. A port is a 16-bit transport-layer endpoint identifier (0–65535), not a physical connector. Port 0 is reserved; applications can ask the operating system to allocate a port. TCP and UDP have separate port spaces. An endpoint includes address, transport and port. A TCP flow is distinguished by source/destination addresses and ports plus the protocol. Server ports are often stable while clients typically use temporary ephemeral ports. IANA ranges: 0–1023 system, 1024–49151 user, 49152–65535 dynamic/private. Modern Windows commonly uses 49152–65535 as the default dynamic range; configuration may differ.

| Concept | Meaning | Practical implication |
|---|---|---|
| TCP | Connection-oriented reliable byte stream | Connection establishment and retransmission |
| UDP | Connectionless datagrams | No TCP-style handshake; no delivery guarantee |
| ICMP | Control/error messages at network layer | Ping uses ICMP, not TCP/UDP ports |
| IPv4 / IPv6 | 32-bit / 128-bit addressing | Inspect both address families |
| MAC | Link-layer address | Local-link delivery; not a public host identifier |
| ARP | IPv4-to-link-layer resolution | Neighbor cache is incomplete and not a host inventory |
| NDP | IPv6 neighbor discovery | Uses ICMPv6 rather than ARP |
| DNS | Name and resource-record resolution | DNS failure can coexist with working IP connectivity |
| DHCP | Automatic configuration | Provides leases, gateways, resolvers and other options |
| Default gateway | Next hop for destinations without a more specific route | Needed for off-link communication in typical networks |
| Prefix length | Number of network prefix bits | /24 = 255.255.255.0; /16 = 255.255.0.0 |
| Loopback | 127.0.0.1 or ::1 | Tests local host, not external reachability |
| Wildcard bind | 0.0.0.0 or :: | Listens on eligible addresses for that family; does not imply internet exposure |
| Firewall | Policy controlling network traffic | A listening socket can be blocked from remote access |
| TLS | Transport security | Validates identity and protects data when correctly configured |

## 2. Tier A — Eleven required high-priority ports

Memorize these first. Transport indicates typical actual protocol use, not every historical registry assignment.

| Port | Transport | Service | Purpose | Security significance |
|---:|---|---|---|---|
| 21 | TCP | FTP | File transfer control channel | Traditional FTP does not encrypt credentials or data; prefer SFTP or correctly configured FTPS. |
| 22 | TCP | SSH | Encrypted shell, SFTP, remote administration | Verify host keys; use approved authentication and restrict access. |
| 23 | TCP | Telnet | Legacy remote terminal | Normally plaintext; avoid for credentials and administration. |
| 25 | TCP | SMTP | Server-to-server mail delivery | Restrict relaying; TLS behavior depends on server policy; client submission normally uses a different port. |
| 53 | UDP/TCP | DNS | Domain names and resource records | UDP is common; TCP is also required for many DNS operations. Monitor unexpected queries and protect resolver policy. |
| 80 | TCP | HTTP | Web requests/responses | Plain HTTP lacks transport encryption; prefer HTTPS for sensitive data. |
| 443 | TCP; UDP for HTTP/3 | HTTPS | HTTP over TLS; HTTP/3 over QUIC | Validate certificates; encryption does not itself make application content trustworthy. |
| 445 | TCP | SMB | File/printer/resource access | Enforce share/NTFS permissions, supported SMB versions, signing/encryption as appropriate. |
| 3389 | TCP/UDP | RDP | Graphical remote desktop | Require approved authentication, NLA where applicable, restricted network access and monitoring. |
| 5985 | TCP | WinRM HTTP | WS-Management Windows administration | HTTP transport does not automatically mean plaintext authenticated messages; authentication and message encryption matter. |
| 5986 | TCP | WinRM HTTPS | WS-Management over TLS | Use a valid certificate and scoped endpoint access; listener may not be configured. |

FTP data channel is separate from control. In traditional active FTP, server data commonly originates from TCP 20; passive FTP negotiates a separate server port. SFTP uses SSH and is not FTP over TLS. SMTP port 25 commonly handles mail transfer; 587 is submission (often STARTTLS), 465 implicit TLS submission. HTTPS port 443 is also used by services other than conventional web browsing. SMB 445 is modern direct-hosted SMB; TCP 139 is legacy NetBIOS session transport. WinRM and RDP are management services, not automatic authorization. A port being listed as a standard assignment does not establish that it is listening on a particular host.

## 3. Tier B — Enterprise and SOC ports

| Port | Typical transport | Service | Purpose / operational note |
|---:|---|---|---|
| 20 | TCP | FTP data | Traditional active mode; passive mode varies |
| 67/68 | UDP | DHCPv4 | Server/client configuration messages |
| 88 | TCP/UDP | Kerberos | Authentication tickets; time and DNS matter |
| 110 | TCP | POP3 | Mail retrieval; plaintext unless protected |
| 123 | UDP | NTP | Time synchronization; important for event correlation |
| 135 | TCP | MS-RPC Endpoint Mapper | Helps clients discover RPC service endpoints |
| 137 | UDP (TCP possible for name service) | NetBIOS Name Service | Legacy name resolution |
| 138 | UDP | NetBIOS Datagram | Legacy datagram service |
| 139 | TCP | NetBIOS Session | Legacy SMB transport |
| 143 | TCP | IMAP | Mail access; use TLS appropriately |
| 161/162 | UDP commonly | SNMP | Queries / traps; prefer securely configured SNMPv3 |
| 389 | TCP; UDP for CLDAP | LDAP | Directory operations; TLS/signing depends on configuration |
| 464 | TCP/UDP | Kerberos password change | Kerberos password operations |
| 465 | TCP | SMTP submission | Implicit TLS |
| 587 | TCP | SMTP submission | Authenticated submission, commonly STARTTLS |
| 636 | TCP | LDAPS | LDAP over TLS |
| 993 | TCP | IMAPS | IMAP over TLS |
| 995 | TCP | POP3S | POP3 over TLS |
| 1433 | TCP | MSSQL | Common default database engine listener |
| 1434 | UDP | SQL Browser | Named instance discovery, when used |
| 1812/1813 | UDP commonly | RADIUS | Authentication / accounting |
| 3268/3269 | TCP | Global Catalog / GC TLS | Forest-wide directory searches |
| 3306 | TCP | MySQL | Database listener |
| 5353 | UDP | mDNS | Local multicast name resolution |
| 5355 | UDP/TCP | LLMNR | Link-local name resolution |
| 5432 | TCP | PostgreSQL | Database listener |
| 546/547 | UDP | DHCPv6 | Client/server configuration |
| 5900 | TCP | VNC/RFB | Common remote framebuffer endpoint; security varies |
| 6379 | TCP | Redis | Data-store listener; restrict network and authentication |
| 8080/8443 | TCP commonly | Alternate web ports | Common conventions, not evidence of HTTP/HTTPS |
| 9389 | TCP | ADWS | Active Directory Web Services |
| 49152–65535 | TCP/UDP | Dynamic/private range | Ephemeral ports and commonly dynamic Windows RPC ports; exact range configurable |

## 4. Tier A — Essential commands, explained individually

Run one at a time. All inspection and diagnostic examples below are non-configuration-changing. Network tests send traffic; execute only against authorized hosts. A missing result is not proof that a host or service does not exist.

| Priority | Command | Meaning / what to inspect |
|---|---|---|
| 1 | `whoami` | Current Windows security context, typically DOMAIN\\user or COMPUTER\\user. |
| 1 | `hostname` | Current computer name; not necessarily a complete DNS name. |
| 1 | `ipconfig` | Addresses, subnet masks, gateways and suffixes. |
| 1 | `ipconfig /all` | /all adds MAC address, DNS/DHCP servers, DHCP status and lease details. |
| 1 | `Get-NetAdapter` | Adapter name, status, MAC, link speed and description; virtual adapters may appear. |
| 1 | `Get-NetIPConfiguration` | Structured IP address, gateway and DNS summary for interfaces. |
| 1 | `Get-NetIPInterface -AddressFamily IPv4` | Interface properties; -AddressFamily excludes IPv6 rows. |
| 1 | `Get-NetIPAddress -AddressFamily IPv4` | Configured IPv4 addresses and prefixes, not an enumeration of other hosts. |
| 1 | `arp -a` | IPv4 ARP cache; -a displays current cache entries per interface. |
| 1 | `Get-NetNeighbor` | IPv4/IPv6 neighbor entries and reachability state. |
| 1 | `route print -4` | IPv4 routing table; destination, mask, gateway, interface, metric. |
| 1 | `Get-NetRoute -AddressFamily IPv4` | Structured IPv4 routes; prefix matching precedes metric comparison. |
| 1 | `nslookup example.com` | DNS query; uses configured resolver. No login required. |
| 1 | `Resolve-DnsName -Name example.com -Type A -DnsOnly` | DNS-only IPv4 record query; result depends on resolver and connectivity. |
| 1 | `ping -n 4 127.0.0.1` | Four IPv4 loopback ICMP requests; does not test Internet or a TCP port. |
| 1 | `Test-NetConnection -ComputerName localhost -Port 22` | Tests local TCP reachability of port 22; inspect TcpTestSucceeded. |
| 1 | `netstat -ano` | -a all connections/listeners; -n numeric endpoints; -o owning process ID. |
| 1 | `Get-NetTCPConnection -State Listen` | TCP listeners as objects; Listen is PowerShell's state spelling. |
| 1 | `Get-NetTCPConnection -State Established` | Active TCP connections; excludes listeners. |
| 1 | `Get-NetUDPEndpoint` | Bound UDP sockets; not TCP sessions. |
| 1 | `Get-Service -Name sshd,WinRM` | Status of installed remote-management services; absent names may error. |
| 2 | `Get-DnsClientServerAddress -AddressFamily IPv4` | Configured IPv4 resolvers for interfaces. |
| 2 | `ipconfig /displaydns` | DNS resolver cache; local cache does not prove a live DNS answer. |
| 2 | `Get-DnsClientCache` | Structured view of cached DNS data. |
| 2 | `tracert -d -h 10 127.0.0.1` | Numeric hop trace, maximum ten hops; loopback is only a syntax example. Use an approved routed destination for meaningful tracing. |
| 2 | `pathping -n -h 10 127.0.0.1` | Route and latency/loss analysis; meaningful on an authorized routed path. |
| 2 | `netstat -r` | Routing information. |
| 2 | `netstat -s` | Protocol statistics; counters are aggregate, not packet contents. |
| 2 | `Get-NetConnectionProfile` | Network profile category and connectivity metadata. |
| 2 | `Get-NetFirewallProfile` | Firewall profile configuration; may require suitable rights. |
| 2 | `Test-WSMan -ComputerName localhost` | WS-Management response; not proof of authorized remote shell access. |
| 2 | `ssh -V` | Local SSH client version; no remote connection. |
| 2 | `Get-Command Get-NetTCPConnection` | Find cmdlet and module availability. |
| 2 | `Get-Help Get-NetTCPConnection -Examples` | Review local help examples, if installed. |

## 5. Practical recipes and output interpretation

### A. Establish identity and interface baseline

```powershell
whoami
hostname
Get-NetAdapter | Select-Object Name,Status,LinkSpeed
Get-NetIPAddress -AddressFamily IPv4 |
    Select-Object InterfaceAlias,InterfaceIndex,IPAddress,PrefixLength,PrefixOrigin,AddressState
Get-NetIPConfiguration
```

The pipe transfers objects; Select-Object chooses columns, not underlying system settings. InterfaceIndex is a host-local identifier; PrefixOrigin Dhcp indicates DHCP origin; AddressState Preferred normally means usable subject to routing/policy. An adapter showing Up does not prove Internet access. Multiple interfaces do not establish packet forwarding.

### B. Diagnose DNS and routing without changing settings

```powershell
Get-DnsClientServerAddress -AddressFamily IPv4
Resolve-DnsName -Name example.com -Type A -DnsOnly
Get-NetRoute -DestinationPrefix '0.0.0.0/0'
Get-NetNeighbor -AddressFamily IPv4
```

-Name selects query name; -Type A requests IPv4 records (AAAA for IPv6). -DnsOnly prevents LLMNR/NetBIOS fallback. A successful DNS lookup is not proof of web access. NXDOMAIN means the resolver reports that name does not exist; a timeout means no response within the allowed time. A local firewall, resolver outage, configuration or restricted lab egress may cause failure. Route prefix 0.0.0.0/0 is the IPv4 default route. Multiple default routes may exist. Neighbor state is transient; stale entries are not necessarily failures.

### C. Understand listening and established ports

```powershell
netstat -ano
Get-NetTCPConnection -State Listen |
    Select-Object LocalAddress,LocalPort,State,OwningProcess |
    Sort-Object LocalPort
Get-NetTCPConnection -State Established |
    Select-Object LocalAddress,LocalPort,RemoteAddress,RemotePort,OwningProcess
Get-NetUDPEndpoint |
    Select-Object LocalAddress,LocalPort,OwningProcess
```

Illustrative output, not measured:

```text
LocalAddress    LocalPort    State          OwningProcess
0.0.0.0         22           Listen         1234
127.0.0.1       8080         Listen         5678
```

The first socket uses the IPv4 wildcard; the second is bound to loopback only. PID is a process identifier, not a user identity. PIDs can be reused. To correlate a single observed PID, replace the illustrative number with the actual value:

```powershell
Get-Process -Id 1234
tasklist /FI "PID eq 1234"
```

Process metadata may be restricted. Do not stop processes merely because a port is unexpected. Identify the owner and configuration, confirm authorization and examine firewall reachability and event evidence. A socket inventory is not a remote port scan.

| TCP state | Meaning |
|---|---|
| LISTENING / Listen | Socket awaits connections |
| ESTABLISHED / Established | TCP connection established |
| SYN_SENT / SynSent | Connection initiation sent |
| SYN_RECEIVED / SynReceived | Connection initiation received |
| FIN_WAIT_1 / FinWait1 | Close initiated |
| FIN_WAIT_2 / FinWait2 | Waiting for peer's close |
| CLOSE_WAIT / CloseWait | Peer closed; local application has not completed closing |
| TIME_WAIT / TimeWait | Closed connection retained temporarily |
| CLOSED / Closed | Not an established connection |

### D. Test one known service safely

```powershell
Test-NetConnection -ComputerName localhost -Port 22 -InformationLevel Detailed
```

-ComputerName is destination, -Port is the TCP destination port, -InformationLevel Detailed adds diagnostic fields. Inspect RemoteAddress, RemotePort, InterfaceAlias, SourceAddress and TcpTestSucceeded when present. A True TCP result means connection succeeded at transport level from this location; it does not prove SSH authentication, application identity, version or security. False can mean a missing listener, firewall, address-family mismatch, route or other connectivity problem. The localhost test does not prove external reachability. Ping failure is not equivalent to TCP failure. Do not test an arbitrary remote service without permission.

### E. Correlate with Windows event logs (Section 18)

```powershell
Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2,3} -MaxEvents 10 |
    Select-Object TimeCreated,Id,ProviderName,LevelDisplayName
```

The level array requests Critical, Error and Warning; -MaxEvents limits output. DNS Client warnings from Section 18 demonstrate how network symptoms can appear in logs. Correlate with time, provider and host; avoid publishing sensitive raw records. No log changes are needed.

## 6. Commands requiring change approval — do not execute on active lab SSH adapter

| Command family | Purpose | Why it needs care |
|---|---|---|
| ipconfig /release, /renew | Release/renew DHCP leases | May interrupt network and remote management |
| ipconfig /flushdns | Clear local resolver cache | Changes diagnostic evidence and resolution state |
| New-NetIPAddress | Add address | Requires approved IP/prefix and conflict avoidance |
| Set-NetIPAddress | Modify existing address properties | Not a new-address command; can disrupt connectivity |
| Set-NetIPInterface | Modify DHCP, metrics, MTU | Changes route and interface behavior |
| Set-DnsClientServerAddress | Change resolvers | Can break domain and name resolution |
| Enable/Disable/Restart-NetAdapter | Change link state | May immediately disconnect current SSH/RDP |
| New/Remove-NetRoute | Modify route table | Can break connectivity or reroute traffic |
| New/Set-NetFirewallRule | Modify firewall rules | Changes exposure and access policy |
| WinRM quick configuration / SSH service installation | Configure remote management | Changes listeners, service state and potentially firewall exposure |

Use documented change control, out-of-band console access, backup/baseline, exact interface identification, least privilege, verified endpoint identity and rollback on an owned disposable VM. No real configuration changes are required for Section 19. No broad scans, credential testing, or weakening of authentication are included.

## 7. Troubleshooting decision flow

1. Confirm the device and user (hostname/whoami).
2. Check adapter link state and IP configuration.
3. Check route and gateway information; select the longest matching prefix.
4. Verify DNS separately from IP connectivity.
5. Identify the expected local listener and its process.
6. Test only the authorized known endpoint and intended TCP port.
7. If transport works but the application fails, investigate authentication, TLS, application logs and permissions with the responsible administrator.
8. Correlate time-stamped logs; document findings and uncertainty before proposing any change.

Example: a DNS timeout with a functioning established SSH session does not establish that the whole network is down. A listening service bound to 0.0.0.0 may still be inaccessible from another network. A single failed connection does not prove malicious blocking.

## 8. Memorization and practice

- First memorize the eleven Tier A ports. Match each number to service, transport and use.
- Explain DNS versus ARP versus DHCP without notes.
- Explain LISTENING versus ESTABLISHED and why listening is not proof of exposure.
- Explain IP address versus MAC address versus port versus PID.
- Run ipconfig /all and Get-NetIPConfiguration on an owned Windows machine, compare fields and redact identifiers when sharing.
- Inspect local TCP listeners and identify one process without stopping it.
- Test an already-authorized local TCP service and distinguish the TCP result from successful authentication.
- Repeat the Section 18 event query on an authorized lab if desired. No installation or change necessary.

## 9. Primary references

- [IANA Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers)
- [Microsoft Windows service overview and network port requirements](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements)
- [Microsoft Windows command reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Microsoft NetTCPIP module](https://learn.microsoft.com/en-us/powershell/module/nettcpip/?view=windowsserver2022-ps)
- [Microsoft Get-NetTCPConnection](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-nettcpconnection?view=windowsserver2025-ps)
- [Microsoft Resolve-DnsName](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname?view=windowsserver2022-ps)
- [Microsoft tracert](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracert)
- [Microsoft pathping](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/pathping)
- [Microsoft RDS ports](https://learn.microsoft.com/en-us/troubleshoot/windows-server/remote/ports-used-by-rds)

References checked for the supplemental guide on December 11, 2026. Port conventions are not permission to connect. Specific command output depends on host configuration, permissions and available modules. Commands were documented, not executed; no changes to assessment progress or earned XP claimed.
