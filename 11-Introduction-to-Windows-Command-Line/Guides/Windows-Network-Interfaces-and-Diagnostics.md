# Windows network interfaces and diagnostics

## Windows networking foundations

The supplied lesson uses an IT administrator checking a workstation and reviewing remote administration. Windows uses the familiar TCP/IP stack, while domain membership, service protocols and management tools are particularly important in enterprise environments.

| Protocol | Typical ports | Purpose |
|---|---|---|
| SMB | TCP 445 | File/resource sharing, with access control and authentication |
| NetBIOS over TCP/IP | UDP 137/138, TCP 139 | Legacy naming, datagram and session services |
| LDAP | TCP 389 (UDP for CLDAP); TCP 636 for LDAPS | Directory queries and directory-based authentication operations |
| LLMNR | UDP/TCP 5355 | Link-local multicast name resolution; not routed normally |
| DNS | UDP/TCP 53 | Name resolution and other resource records |
| HTTP / HTTPS | TCP 80 / 443 | Web application communication, HTTPS uses TLS |
| Kerberos | TCP/UDP 88 | Ticket-based authentication |
| WinRM | TCP 5985 / 5986 | WS-Management, HTTP / HTTPS listeners |
| RDP | TCP/UDP 3389 | Remote graphical desktop |
| SSH | TCP 22 | Encrypted remote shell and related services |

Supplemental accuracy notes: ports are conventional defaults, not proof of protocol. LDAP is an open standard, not itself an open-source implementation. Authentication and authorization are distinct. DNS resolves many types of records, not only addresses. The lesson's example of a website and public resolver should not be interpreted as the site's actual IP address. NetBIOS is an API/interface concept; NBT is NetBIOS over TCP/IP, and NBT-NS is its naming service. Modern SMB generally runs directly over TCP 445. HTTPS confidentiality depends on valid TLS and certificate verification. Kerberos tickets establish identity and service access subject to separate authorization.

### Local and remote access

Local console use versus an authorized remote shell or GUI. The current lab already provides remote access; no installation or enablement is required for its questions. A multi-homed host has interfaces on multiple networks, but does not necessarily forward packets. Diagnose interfaces without assuming network reachability or permissions.

### Native Windows inspection

```powershell
ipconfig
ipconfig /all
arp -a
nslookup localhost
netstat -an
```

ipconfig displays addresses, masks, gateways, and suffixes; /all adds adapter descriptions, MAC, DNS servers, DHCP status, lease timing and related fields. A DHCP lease is dynamic configuration, not a permanent address guarantee. DNS suffix and domain membership are related but distinct. The lesson's historical example shows a DHCP-configured interface and a manually configured second network. Do not copy its transient addresses into a live system. Use fictional documentation networks 192.0.2.0/24 and 198.51.100.0/24 in examples.

ARP maps IPv4 addresses to link-layer addresses on a local link; for an off-link destination it generally resolves the next-hop router rather than the remote destination. Dynamic entries expire; broadcast and multicast mappings may be static and do not indicate separate connected hosts. IPv6 uses Neighbor Discovery. A cache is not a complete host inventory. The lesson shows a DNS query returning an address after an initial timeout; this does not establish that all DNS servers or reverse lookups are healthy. A server name of Unknown can indicate missing reverse resolution.

netstat -a includes connections and listening endpoints; -n displays numeric addresses and ports. TCP LISTENING indicates a socket waiting for connections, not reachability through the firewall. ESTABLISHED is an active TCP connection; UDP is connectionless and has no comparable TCP state. 0.0.0.0 is the IPv4 wildcard bind, [::] the IPv6 wildcard; neither means the public internet can necessarily connect. Local port 22 may indicate an SSH server, but verify service identity. Source examples show common Windows management ports and one SSH connection; actual lab data was not collected.

## PowerShell networking diagnostics

```powershell
Get-NetAdapter
Get-NetIPInterface
Get-NetIPAddress
Get-NetIPConfiguration
Get-NetNeighbor
Get-NetRoute
Get-DnsClientServerAddress
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
Test-NetConnection -ComputerName localhost -Port 22
```

Get-NetAdapter shows link-level adapter information. Get-NetIPInterface shows IP-family interface settings such as interface index, alias, MTU, metric, DHCP and connection state; an adapter can have separate IPv4 and IPv6 rows. Get-NetIPAddress returns configured addresses, interface index/alias, address family, PrefixLength, origin, state and lifetimes. Get-NetIPConfiguration combines address, gateway and DNS information. Get-NetNeighbor shows IPv4/IPv6 neighbor cache. Get-NetRoute reads route entries (destination prefix, next hop, interface and metric). Get-DnsClientServerAddress lists resolvers by interface/address family. The TCP and UDP endpoint commands present structured objects. Test-NetConnection with explicit localhost and port tests TCP reachability on the same host, not external access.

```powershell
Get-NetIPInterface -AddressFamily IPv4 |
    Select-Object InterfaceIndex,InterfaceAlias,Dhcp,ConnectionState
Get-NetIPAddress -AddressFamily IPv4 |
    Select-Object IPAddress,InterfaceIndex,InterfaceAlias,PrefixLength
Get-NetRoute -DestinationPrefix '0.0.0.0/0'
Get-DnsClientServerAddress -AddressFamily IPv4
Get-NetTCPConnection -State Established | Select-Object -First 5
```

InterfaceIndex identifies an interface on the host; do not hardcode another machine's index. PrefixLength is network prefix bits: /24 = 255.255.255.0; /16 = 255.255.0.0. MTU is maximum transmission unit; metric influences route selection after longest-prefix matching. DHCP allocates network settings; DNS resolves names. AddressState Preferred indicates an address generally usable for communication, subject to routing and policy. ActiveStore reflects active settings.

### Configuration commands — conceptual only on this lab

| Cmdlet | Purpose |
|---|---|
| Set-NetAdapter | Modify supported link-level adapter properties |
| Set-NetIPInterface | Modify DHCP, interface metric, MTU and other IP-interface settings |
| New-NetIPAddress | Create a new address configuration |
| Set-NetIPAddress | Modify an existing address configuration, such as prefix length |
| Disable-NetAdapter | Disable adapter |
| Enable-NetAdapter | Enable adapter |
| Restart-NetAdapter | Restart adapter |

Important correction to source: Set-NetIPAddress does not create a new address; IPAddress identifies the existing address. New-NetIPAddress creates an address. The source changes interface index 25 but checks 20, so its output does not establish verification of the same interface. On a personal disposable VM with console access, document baseline, obtain approved addressing, gateway/DNS settings and rollback procedure, confirm interface identity, apply change, verify and restore if needed. Never disable DHCP, change addresses or restart the adapter carrying the current SSH session just for these questions. No actual modification is required.

Test-NetConnection can check ICMP or TCP, with route diagnostics in appropriate parameter sets. Specify destination; the no-argument source example chooses a default external destination, unnecessary here. Ping failure does not prove a service is unreachable; TCP success does not establish authentication or application health.

## References
Official Microsoft Learn documentation consulted December 11, 2026:
- [NetTCPIP module](https://learn.microsoft.com/en-us/powershell/module/nettcpip/?view=windowsserver2019-ps)
- [Get-NetIPAddress](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipaddress)
- [Set-NetIPAddress](https://learn.microsoft.com/powershell/module/nettcpip/set-netipaddress)
- [New-NetIPAddress](https://learn.microsoft.com/en-us/powershell/module/nettcpip/new-netipaddress?view=windowsserver2025-ps)
- [WinRM installation and configuration](https://learn.microsoft.com/en-us/windows/desktop/winrm/installation-and-configuration-for-windows-remote-management)
- [WinRM security considerations](https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/winrm-security?view=powershell-7.6)
- [OpenSSH installation](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse)
- [OpenSSH server configuration](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration)
- [WSMan platform limitations](https://learn.microsoft.com/en-us/powershell/scripting/learn/remoting/wsman-remoting-in-powershell-core?view=powershell-7.4)
- [PowerShell SSH remoting](https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/ssh-remoting-in-powershell?view=powershell-7.6)
