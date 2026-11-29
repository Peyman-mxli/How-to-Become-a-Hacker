# Windows and WSL2 VPN diagnostics

[Lesson](../04-Connecting-Using-VPN.md) | [WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking) | [WSL troubleshooting](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting). Windows 11 + WSL2 already used; WSL integrated environment not strong isolation for untrusted labs. Prefer Pwnbox or dedicated VM for HTB private networks; do not connect host or development environment to hostile lab unnecessarily. WSL NAT/mirrored networking, VPN client and firewall influence compatibility. Windows routes not necessarily guest routes.
```powershell
Get-NetAdapter
Get-NetIPConfiguration
Get-NetRoute -AddressFamily IPv4
wsl -l -v
```
Get-NetAdapter interfaces, Get-NetIPConfiguration addresses/gateways, Get-NetRoute route table, -AddressFamily IPv4 filter, wsl -l -v list/state/version.
```bash
ip -br addr
ip route
ip -6 route
ls -l /dev/net/tun
```
ip -br addr brief, ip route routes, -6 IPv6, ls -l path details; TUN device presence does not prove capability. For troubleshooting check actual platform, profile and routing separately, avoid competing VPNs; consult vendor documentation, do not disable firewalls or edit .wslconfig without specific diagnosis. If OpenVPN needed use approved dedicated guest and official repository, not required today. No local execution. Keep actual UniTrack/ProTrack-MX data separate from lab.