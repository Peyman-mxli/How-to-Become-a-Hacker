# HTB VPN workstation security and troubleshooting

[Lesson](../04-Connecting-Using-VPN.md) | [Academy VPN](https://help.hackthebox.com/en/articles/12710285-connecting-to-academy-vpn). Treat training network as untrusted. Dedicated patched guest, restricted integration, no client evidence/credentials, protected .ovpn, no unnecessary web/SSH exposure, keys and restricted policies if SSH required. Firewall least privilege; VM isolation not absolute. Read-only:
```bash
ss -lntup
```
-l listening, -n numeric, -t TCP, -u UDP, -p process info as permitted. 127.0.0.1:5000 loopback vs 0.0.0.0:5000 all IPv4 addresses, actual reachability varies. Never expose actual university records. Verify connection method -> correct profile/client -> log -> tunnel address/interface -> routes -> assigned service only. No blind configuration changes.
## Configuration file not found
```bash
pwd
ls -l -- user.ovpn
```
Check directory and actual filename; do not publish profile contents.

## OpenVPN command not found
```bash
command -v openvpn
```
Check client existence; install official supported software only when required.

## Authentication or TLS error
```bash
openvpn --version
date -u
```
Review error, correct current profile, server and clock. Never disable certificate verification.

## Tunnel interface missing
```bash
ip -br addr
ip link show dev tun0
```
Check initialization, permissions and actual interface name.

## Connected but target unreachable
```bash
ip route
ip route get 10.129.25.40
```
Check assigned target status and intended route. Illustrative address, not an assigned target.

## Slow or intermittent connectivity
```bash
ip link show dev tun0
ip route
```
Follow official server, transport and MTU troubleshooting; do not change routes or MTU blindly.
pwd current dir, ls -l details, -- ends options, date -u UTC. Read-only commands and illustrative target. For slow links follow official HTB server/TCP/MTU procedures. Do not disable validation/firewall. Redact secrets from support logs, do not publish private profile. Pwnbox vs local one approved path. No live lab. For UniTrack/ProTrack-MX maintain separate synthetic staging and least privilege.