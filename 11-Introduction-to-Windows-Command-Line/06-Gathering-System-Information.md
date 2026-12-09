# 06 — Gathering System Information

December 8, 2026 | Independent study notes

[Module index](README.md) · [Previous section](05-Working-with-Directories-and-Files-CMD.md)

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

## Current identity, token privileges and groups

```cmd
whoami
whoami /priv
whoami /groups
whoami /all
```

WHOAMI prints the current security identity, conventionally authority\\user (computer or domain). It reports the current process token rather than all identities or entitlements in the organization. The course shows a local training account; its name is illustrative and does not establish the hostname of the current exercise.

| Example privilege | Meaning | Sample state |
|---|---|---|
| SeShutdownPrivilege | Shut down system | Disabled |
| SeChangeNotifyPrivilege | Bypass traverse checking (not arbitrary file access) | Enabled |
| SeUndockPrivilege | Undock machine | Disabled |
| SeIncreaseWorkingSetPrivilege | Increase process working set | Disabled |
| SeTimeZonePrivilege | Change time zone | Disabled |

A disabled privilege listed in a token is distinct from an absent privilege. Enabled does not imply administrator or unrestricted access; access checks and policy still apply.

WHOAMI /GROUPS prints group names, type, SID and attributes. Source examples include Everyone (S-1-1-0), BUILTIN Users (S-1-5-32-545), Performance Log Users (S-1-5-32-559), Interactive, Console Logon, Authenticated Users, This Organization, Local account, LOCAL, NTLM Authentication, and Medium Mandatory Level (S-1-16-8192). These include group memberships, logon identifiers and an integrity label, which is not an ordinary group. Mandatory/enabled attributes describe token membership; deny-only memberships may occur in other tokens. Medium integrity alone does not prove all permissions. /all combines identity, SID, groups and privileges. Distinguish account database membership from the current token, which may not reflect later changes until a new logon.

## Local users and groups

```cmd
net user
net localgroup
net group
net helpmsg 3515
```

NET USER without additional arguments lists accounts in the local account database on a member workstation, not all users who ever signed in. The source lists Administrator, DefaultAccount, Guest, a training user and WDAGUtilityAccount. Presence does not imply enabled status or usable credentials. NET LOCALGROUP lists local groups; examples include Administrators, Users, Backup Operators, Event Log Readers, Remote Desktop Users, Remote Management Users, Hyper-V Administrators, IIS_IUSRS, Network Configuration Operators, Performance Log/Monitor Users and others. A list of groups is not a list of current user's memberships; use WHOAMI /GROUPS for the latter. NET GROUP concerns domain groups and may require a domain controller or /domain with appropriate reachability and authorization. The lesson's standalone workstation returned error 3515 when NET GROUP was run; NET HELPMSG 3515 explains it. Domain membership alone does not mean every domain user can log on to every host; logon rights, policy, account status and authentication matter.

## Shared resources

```cmd
net share
net view
```

NET SHARE lists resources shared by the local host, subject to rights. Source examples are C$ (administrative drive share), ADMIN$ (Windows directory), IPC$ (IPC), and Records (a custom share with a remark). A listed share is not evidence of effective access. Both SMB share permissions and NTFS permissions matter; do not read, write or alter resources without approved scope. NET VIEW reports discoverable computers/resources where network services and discovery permit; output may be empty or fail because of configuration, permissions or connectivity. It is not a complete resource inventory. No remote share access or modification was performed.

## Defensive interpretation

Log collection, process telemetry, EDR (endpoint detection and response) and NIDS (network intrusion detection system) can provide context for investigation. CMD and NET commands are legitimate administration tools; a command alone is not proof of compromise. Review account, parent process, host, time, frequency, scope and supporting events. Avoid blanket detection conclusions and distinguish findings from inferred risk.

## Assessment and practical status

Two mandatory questions, +30 XP each, and +15 section reward displayed. The first answer was supplied privately from the lesson. The second explicitly requires the assigned target hostname: the supplied interface shows no spawned target or assigned IP. Historical example hostnames do not prove the actual answer. Earlier SSH timeout remains unresolved. Next practical action: spawn the authorized target, obtain its current IP, and use the existing SSH client with the Academy-provided username and interactive password. Verify the host key and execute hostname after authentication. If connection times out, check active lab and VPN connectivity; do not reuse expired addresses or publish secrets. No live commands, target connection, scan, or assessment acceptance verified in this section.

## Original learning aids

![Eight original panels](Assets/06-Host-Enumeration.svg)

- [System and network information](Guides/CMD-System-and-Network-Information.md)
- [Identity and resources](Guides/CMD-Identity-and-Resources.md)
- [Command reference](Tools/06-System-Information-Commands.md)
- [Three offline interactive views](Assets/06-Host-Enumeration-Interactive.html) — browser functionality not independently tested.

## References

- [Microsoft systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo)
- [Microsoft hostname](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/hostname)
- [Microsoft ver](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ver)
- [Microsoft ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [Microsoft arp](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/arp)
- [Microsoft whoami](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/whoami)
- [Microsoft net user](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/net-user)
- [Microsoft NET command overview](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/net-commands-on-operating-systems)
- [Windows command catalogue](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
