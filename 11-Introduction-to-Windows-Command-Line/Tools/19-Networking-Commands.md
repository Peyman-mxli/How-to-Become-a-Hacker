# Networking command reference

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

## Authorized remote administration

SSH provides encrypted shell access and can transport file operations. Windows OpenSSH is an optional component on many supported releases, and installed by default on Windows Server 2025; availability and state vary. The lesson shows inspecting capabilities with Get-WindowsCapability -Online and selecting OpenSSH entries, then installing missing components and configuring the sshd service. A client needs the client component and the receiving host needs the server; both are not inherently required on each machine. Installation and service/startup changes require authorization and may alter firewall exposure. In this already-provisioned lab do not reinstall or enable services. Windows OpenSSH commonly starts cmd.exe by default, but DefaultShell can be configured. Typing powershell from cmd.exe enters a Windows PowerShell shell. Native SSH shell access is different from PowerShell remoting over SSH, which requires a configured PowerShell 7 subsystem.

### Windows Remote Management

WinRM implements WS-Management. Windows PowerShell remoting commonly uses WSMan. The lesson presents the native quick-configuration operation, interactive sessions and identity tests. HTTP port 5985 and HTTPS port 5986 are standard listener defaults; both are not necessarily enabled simultaneously. Quick configuration can start/configure the service, create a listener and firewall exception; actual changes vary with OS, profiles and existing settings. The source example also changes remote local-account token policy; that is not universal and must not be treated as granting administrative rights to every local user. Authentication, endpoint ACLs, permissions and network policy still apply. Avoid broad TrustedHosts entries; TrustedHosts is not a guarantee of server identity. Prefer Kerberos with a valid domain hostname when appropriate or HTTPS with valid certificates, minimal endpoint privileges, scoped firewall rules and verified identity. WinRM HTTP does not automatically mean plaintext authenticated session traffic; authentication and message protection matter. Do not configure insecure authentication, disable protections or open listeners for this lesson.

Read-only checks on the assigned machine if desired:
```powershell
Get-Service -Name sshd,WinRM
Test-WSMan -ComputerName localhost
```

Test-WSMan checks the WSMan endpoint identity; it does not by itself establish an authenticated authorized PowerShell session. An authenticated test can use Negotiate with appropriate credentials. The source OS-version narrative differs from its displayed value, and a subsequent session prompt uses a different IP; rely on actual verified host identity and version. Enter-PSSession opens an interactive remote PowerShell session when the configured endpoint, authentication and permission requirements are satisfied; Exit-PSSession returns to the caller. Invoke-Command runs approved remote commands without an interactive session. For an authorized preconfigured test VM, use the known DNS hostname and a prompted credential rather than storing passwords in scripts. Microsoft notes WSMan remoting on current non-Windows PowerShell is limited; the historical Pwnbox example is not a universal Linux recipe. For cross-platform ordinary shell access use native SSH; structured SSH remoting requires compatible PowerShell and configured endpoints. Do not weaken authentication to make an example work.

### Assessment and scope

Three conceptual questions, 90 available XP. Private answers supplied from the exact provided source; no mandatory practical or acknowledgment question. No new SSH connection, live commands, network changes, port scan, remote access setup or dependency installation executed for this section. The source explicitly says initial remote access setup is not required in this module. Optional read-only practice can use the assigned lab, one command at a time, with no changes to configuration. Public notes do not publish verbatim assessment responses, temporary endpoints, credentials or real interface identifiers. Platform acceptance and earned XP not independently confirmed. Next section: web interaction using PowerShell, exact source pending.
## Essential networking field reference

**High-priority study material:** [Cybersecurity ports and essential networking commands](../Guides/Essential-Cybersecurity-Ports-and-Networking-Commands.md). This guide includes the eleven core ports requested by the learner, additional enterprise ports, 33 prioritized commands, detailed output interpretation and practical troubleshooting.

### First commands to remember

```powershell
whoami
hostname
ipconfig /all
Get-NetAdapter
Get-NetIPConfiguration
Get-NetIPAddress -AddressFamily IPv4
arp -a
Get-NetNeighbor
route print -4
Get-NetRoute -AddressFamily IPv4
nslookup example.com
netstat -ano
Get-NetTCPConnection -State Listen
Test-NetConnection -ComputerName localhost -Port 22
Get-Service -Name sshd,WinRM
```

These are read-only inspection or scoped diagnostic examples, not an instruction to execute every command. Use authorized endpoints only. A listening socket is not proof of remote reachability or protocol identity; do not change network settings on the interface carrying an active remote session.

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
