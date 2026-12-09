# System and network information

## Method and purpose

Host enumeration means systematically collecting facts about an authorized host and its context. The lesson groups these into general system data (hostname, OS configuration, patches and hardware), networking data (addresses, interfaces, subnets, DNS and resources), basic AD/domain data, and user data (accounts, groups, privileges, environment, tasks and services). The last two categories connect to the previous AD module. Tasks and services are mentioned as information categories, not individually enumerated in this section.

An assumed-breach scenario starts with an apparently unprivileged account. The lesson asks which identity is active, which groups and privileges it has, which resources it can access and what runs under that identity. Use a scoped, repeatable assessment with observed evidence, least privilege and approved rules of engagement. Patch status alone cannot establish security; configuration and authorization errors also matter. A command's availability, quiet output or limited command count does not establish invisibility to monitoring. This study uses local read-only inspection and the assigned training host only.

## General system information

```cmd
systeminfo
hostname
ver
systeminfo /?
systeminfo | more
systeminfo /FO CSV
```

SYSTEMINFO gives a broad snapshot: name, OS, build, manufacturer, configuration, hardware, RAM, BIOS, domain/workgroup, listed hotfixes and network adapters, depending on the host. The supplied historical example is DESKTOP-htb, Windows 10 Pro, 10.0.19042 build 19042, standalone workstation, multiprocessor free. The VER example shows 10.0.19042.2006 (major/minor/build/revision). These are source examples, not live measurements. Windows 11 can also report major version 10.0. Hotfix listings do not guarantee a complete patch history or demonstrate vulnerability. Product name, build and configuration together provide better context.

HOSTNAME prints the computer name on the current execution host; it is not the username, IP or fully qualified domain name. VER is a CMD built-in; from PowerShell use cmd.exe /c ver. SYSTEMINFO /FO CSV selects CSV output; pipe to MORE for paginated reading. All commands are optional read-only examples, not executed here.

## TCP/IP configuration and ARP

```cmd
ipconfig
ipconfig /all
arp /a
```

IPCONFIG reports adapter configuration. The /all switch expands details such as description, physical (MAC) address, DHCP settings, DNS servers and leases where applicable. An IPv4 address is the network-layer identifier assigned to an interface; a subnet mask determines the network/host division; a default gateway is a next hop for traffic outside directly connected networks; DNS maps names to records; DHCP can provide network configuration. A connection-specific DNS suffix is not proof of AD membership. Link-local IPv6 addresses (fe80::/10) are local-link addresses, and a percent suffix can specify an interface zone.

The source shows two adapters with IPv4 addresses in separate /24 networks, each with a gateway and different DNS suffix. This demonstrates multiple interfaces, not proof of forwarding, cross-network reachability or authorization. In an independent fictional illustration, 192.0.2.17/24 and 198.51.100.15/24 belong to different documentation subnets. Actual route selection depends on the routing table and metrics. No live network map is asserted.

ARP resolves local IPv4 next-hop addresses to link-layer addresses. arp /a displays cached mappings grouped by interface. Dynamic mappings are learned and may age out; static entries can include broadcast/multicast mappings and are not necessarily individual computers. The lesson lists three dynamic entries for one adapter and four for the other plus broadcast/multicast rows. Cache presence is not proof of a live host, and absence does not prove a host is unreachable. ARP is not a complete network inventory; off-link traffic usually resolves the gateway's MAC, not the final remote host. No ARP modification, active scan or access to other systems was performed.

Example synthetic output:
```text
Interface: 192.0.2.17
Internet Address   Physical Address     Type
192.0.2.1          02-00-00-00-00-01    dynamic
192.0.2.255        ff-ff-ff-ff-ff-ff    static
```

- [Microsoft systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo)
- [Microsoft hostname](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/hostname)
- [Microsoft ver](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ver)
- [Microsoft ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [Microsoft arp](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/arp)
- [Microsoft whoami](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Microsoft net user](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/net-user)
- [Microsoft NET command overview](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/net-commands-on-operating-systems)
- [Windows command catalogue](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
