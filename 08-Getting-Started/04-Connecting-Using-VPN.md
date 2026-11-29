# 04 — Connecting Using VPN

Source: learner-supplied HTB Getting Started Section 4/23, including historical 2020 OpenVPN output, interface and routing table. Original explanation and clearly identified supplemental technical corrections. Reward +10 displayed, not confirmed earned. No mandatory questions, installations, live connections, target tests, or configuration changes. Historical addresses are instructional, not active assigned targets. Use only authorized labs.

![Original framed VPN atlas](Assets/04-Connecting-Using-VPN.svg)

[Offline interactive routing comparison, longest-prefix explorer, troubleshooting reference and connection verification guide](Assets/04-VPN-Interactive.html). Download HTML and open locally; no network calls. Three interactive controls correspond to the chat widgets (split/full, route selection, troubleshooting); fourth view is an interactive verification checklist added as a supplement. Original recreations, not exact chat UI exports. [Visual index](Assets/README.md).

## 1. VPN fundamentals

Virtual = logical rather than physical dedicated cable; private = authenticated, policy-restricted access; network = communication between connected systems. Secure VPN creates protected channel across shared public infrastructure, allowing authorized access to private resources and reducing eavesdropping/unauthorized modification. Remote employee -> public Internet encrypted tunnel -> firewall -> corporate VPN gateway -> private LAN servers/desktops. Original [HTB diagram](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/77/GettingStarted.png) linked rather than copied. Example: authorized UPBC employee connects from home to approved private admin application; VPN does not automatically grant all resources.

Encapsulation: app creates inner IP packet (header/data), OS chooses route, virtual interface receives matching traffic, VPN encrypts/authenticates and encapsulates, outer IP header plus transport/framing and protected inner packet travels over ISP/public network, VPN gateway validates/decrypts and forwards permitted traffic. Outer address, timing and volume remain observable. Exact framing varies. ISP still carries outer traffic.

## 2. Split and full tunnel (technical clarification)

| Feature | Split | Full |
| --- | --- | --- |
| Private traffic | VPN | VPN |
| General Internet | Normally ordinary route | Normally VPN if egress allowed |
| Observed public IP | Usually ISP egress | Usually VPN egress |
| VPN bandwidth | Selected traffic | Generally more |
| Use | Corporate/lab access | Corporate policy/consumer VPN |

Not every VPN redirects all traffic, unlike a broad reading of supplied lesson. Full tunnel still needs underlying path to VPN endpoint; IPv6, DNS, exceptions and policy routing matter. OpenVPN route directives and redirect-gateway support different routing policies; no profile changes recommended. Interactive comparison toggles split (private via VPN, public direct) and full (both via VPN if permitted). Historical HTB table is split.

## 3. Client-based VPN and SSL VPN

Client-based uses dedicated client (e.g. OpenVPN), network-level access to server-permitted hosts/subnets/apps. Clientless SSL VPN portal uses browser HTTPS/TLS to access published applications, e.g. email/intranet; some enterprise products support network-level access with a client. Corporate policies may grant limited segments for remote workers or broader approved access. SSL = obsolete Secure Sockets Layer, modern TLS = Transport Layer Security. SSL VPN is conventional label, not necessarily browser-only. OpenVPN uses TLS control-channel authentication/negotiation.

## 4. Legitimate VPN uses, privacy and trust

Corporate remote access, public Wi-Fi protection for tunneled traffic, HTB labs, site-to-site connections, privacy from local network. Commercial examples supplied by HTB: [NordVPN](https://nordvpn.com/), [Private Internet Access](https://www.privateinternetaccess.com/); neither required. Consumer privacy VPN distinct from Academy lab VPN. VPN provider may log or have weak practices; local ISP observes endpoint/timing/volume; provider may see traffic metadata and unencrypted traffic; website sees accounts, cookies and fingerprints. HTTPS remains essential beyond VPN gateway. VPN does not guarantee anonymity, privacy, malware protection, or permission to bypass policies. Public IP may change for traffic egressing VPN, not necessarily all traffic. Never use VPN to evade accountability or test without authorization.

## 5. OpenVPN architecture and configuration

OpenVPN Community Edition open source. Client starts connection, server authenticates and permits connectivity, control channel handles authentication/negotiation/management, data channel transports protected packets, profile contains settings and potentially secret certificates/keys, virtual interface connects routing to VPN. UDP or TCP based on server/profile. .ovpn called VPN key in lesson; actually configuration profile. Never publish real file. Logical control/data channels within a connection.

Conceptual nonworking profile (reserved .invalid domain, no credentials):
```openvpn
client
dev tun
proto udp
remote vpn.example.invalid 1194
remote-cert-tls server
nobind
persist-key
persist-tun
verb 3
```

client enables client mode; dev tun Layer 3 interface; proto udp transport; remote specifies server and port (1194 conventional, not HTB guarantee); remote-cert-tls server requires appropriate certificate usage; nobind avoids fixed local port; persist-key and persist-tun retain state across certain restarts; verb 3 log verbosity. Use actual Academy-generated profile, don't invent credentials/change security options. Verify official docs.

## 6. Connecting to Academy (reference only)

Dedicated Linux VM recommended for untrusted training network; Pwnbox browser workstation handles connectivity; Docker-based Academy exercises can use assigned endpoint without separate VPN. Private VM target typically requires Academy VPN when local. Do not confuse Academy and main HTB packs. Select appropriate server and download assigned profile per module instructions; use one approved connection path. Private targets may lack public egress as described in source; not universal claim for all labs.

Read-only client check:
```bash
command -v openvpn
openvpn --version
```
command -v locates executable; --version prints installed version/build capabilities. Only install supported client from trusted repositories if later required. In dedicated Linux guest, actual connection commands:
```bash
sudo openvpn user.ovpn
# Explicit equivalent (choose one):
sudo openvpn --config user.ovpn
```
sudo elevated privileges for interface/routes; openvpn client; --config file selector; user.ovpn placeholder actual downloaded filename. Keep foreground terminal running; Ctrl+C terminates foreground session. No connection executed. If installed later, follow official download/OS guidance and actual HTB instructions.

## 7. Interpreting historical OpenVPN log

Source dated Thu Dec 10 18:42:41 2020. Do not install obsolete versions to reproduce it. Historical output is not observed learner connection.
| Field | Meaning |
| --- | --- |
| OpenVPN 2.4.9 | Historical client version (Dec 10 2020) |
| x86_64-pc-linux-gnu | 64-bit Linux build platform |
| SSL (OpenSSL) | Cryptographic library support |
| LZO, LZ4 | Compression library support |
| EPOLL | Linux event notification |
| PKCS11 | Cryptographic token interface |
| MH/PKTINFO | Multihoming and packet information capabilities |
| AEAD | Authenticated Encryption with Associated Data support |
| built on Apr 21 2020 | Executable build date |
| OpenSSL 1.1.1g (21 Apr 2020) | Historical library version |
| LZO 2.10 | Historical library version |
| Outgoing Control Channel Authentication | Outbound control traffic authentication |
| Incoming Control Channel Authentication | Inbound control traffic authentication |
| SHA256 for HMAC authentication | Keyed message authentication using SHA-256 |
| AF_INET | IPv4 address family |
| R=[212992->212992] | Receive buffer before and after |
| S=[212992->212992] | Send buffer before and after |
| UDP link local: (not bound) | No explicitly bound fixed local endpoint at this stage |
| `<SNIP>` | Omitted portion of source log |
| Initialization Sequence Completed | Initialization succeeded; reachability not yet proven |
Build capabilities do not mean enabled; compression support is not recommendation. HMAC is keyed integrity/authentication, not encryption; AEAD provides encryption/authentication; OpenSSL implements cryptography. Initialization success is first confirmation, not proof of service reachability. Verification: process -> auth/negotiation -> initialization -> interface/routes -> assigned service only if needed.

## 8. TUN and TAP; interface output

TUN Layer 3 IP packets, routed VPN; TAP Layer 2 Ethernet frames, possible bridging. Names/drivers vary. Legacy ifconfig from net-tools displays interfaces. Modern equivalents:
```bash
ifconfig
ip -br addr
ip addr show dev tun0
ip link show dev tun0
```
-br brief; addr addresses; link interface state; show displays; dev selects interface. No install net-tools necessary. Historical source shows IPv4 10.10.x.2 (masked) and 255.255.254.0, IPv6 global-scope and link-local examples with /64 (the historical source uses dead:beef:1::2000 and fe80::d82f:301a:a94a:8723), not live values. The exact 2020 remote VPN endpoint is not supplied.
| Field | Meaning |
| --- | --- |
| tun0 | Virtual tunnel interface |
| flags=4305 | Numeric flags |
| UP | Administratively enabled |
| POINTOPOINT | Point-to-point semantics |
| RUNNING | Operational flag under driver semantics |
| NOARP | Traditional ARP not used |
| MULTICAST | Multicast capability |
| mtu 1500 | Maximum transmission unit in bytes |
| inet | IPv4 address |
| netmask | IPv4 subnet mask |
| destination | Reported point-to-point peer/destination field |
| inet6 | IPv6 address |
| prefixlen 64 | 64-bit IPv6 prefix |
| `scopeid 0x0 <global>` | Global scope, not proof of public reachability |
| fe80:: | Link-local prefix |
| `scopeid 0x20 <link>` | Link-local scope |
| unspec | Unspecified link-layer address representation |
| txqueuelen | Transmit queue length |
Zero-filled unspec is not normal Ethernet MAC; TUN handles IP. Reported destination field not proof of distinct gateway identity. MTU actual configuration varies; do not change blindly.

## 9. Subnet calculation

Historical 10.10.14.0/23 mask 255.255.254.0. 32-23=9 host bits, 2^9=512 addresses; conventional usable 510; first 10.10.14.1, last 10.10.15.254, broadcast 10.10.15.255. Contains 10.10.14.0–255 and 10.10.15.0–255. Point-to-point VPN allocation semantics may differ; not a promise of available HTB IPs.

## 10. Route table

Source: netstat -rn (r routes; n numeric without name lookup). Modern ip route.
| Destination | Gateway | Genmask | Flags | MSS | Window | irtt | Iface |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 0.0.0.0 | 192.168.1.2 | 0.0.0.0 | UG | 0 | 0 | 0 | eth0 |
| 10.10.14.0 | 0.0.0.0 | 255.255.254.0 | U | 0 | 0 | 0 | tun0 |
| 10.129.0.0 | 10.10.14.1 | 255.255.0.0 | UG | 0 | 0 | 0 | tun0 |
| 192.168.1.0 | 0.0.0.0 | 255.255.255.0 | U | 0 | 0 | 0 | eth0 |

Destination network; Gateway next hop; Genmask netmask; Flags attributes (U up, G gateway); MSS legacy route maximum segment size; Window legacy TCP window; irtt initial round-trip time; Iface outgoing interface. Gateway 0.0.0.0 on connected routes means no separate next hop specified.
Simplified modern equivalent, not newly observed:
```text
default via 192.168.1.2 dev eth0
10.10.14.0/23 dev tun0
10.129.0.0/16 via 10.10.14.1 dev tun0
192.168.1.0/24 dev eth0
```
Longest prefix in applicable table: compare first prefix bits; more specific beats default. /16 lab route via tun0, /23 connected tunnel via tun0, /24 local Ethernet, /0 default via eth0. Source 10.129.0.0/16 is historical, not current allocation guarantee. Offline explorer accepts IPv4 address, validates octets, computes floor(address integer / 2^(32-prefix)), compares prefix, selects largest bits; no packets.
| Illustrative destination | Match | Interface | Next hop |
| --- | --- | --- | --- |
| 10.129.25.40 | 10.129.0.0/16 | tun0 | 10.10.14.1 |
| 10.10.15.12 | 10.10.14.0/23 | tun0 | Direct |
| 192.168.1.50 | 192.168.1.0/24 | eth0 | Direct |
| 203.0.113.10 | 0.0.0.0/0 | eth0 | 192.168.1.2 |
Policy routing, metrics, IPv6 and multiple tables beyond simple example.
```bash
netstat -rn
ip route
ip route get 10.129.25.40
```
ip route get asks kernel for route, no test packet; example destination not assigned target.

## 11. Windows and WSL2

Dedicated VM or managed Pwnbox preferred for untrusted private lab. WSL2 integrated Windows filesystem/network, not strong isolated sandbox. Use WSL for CLI study; Windows host diagnostics do not necessarily reveal guest routes.
```powershell
Get-NetAdapter
Get-NetIPConfiguration
Get-NetRoute -AddressFamily IPv4
wsl -l -v
```
Get-NetAdapter lists adapters; Get-NetIPConfiguration IP/gateways; Get-NetRoute routes; -AddressFamily IPv4 selects IPv4; wsl -l -v lists distributions, state, version.
```bash
ip -br addr
ip route
ip -6 route
ls -l /dev/net/tun
```
ip -br addr brief interface addresses, ip route IPv4 routing, -6 IPv6 routing, ls -l /dev/net/tun checks device path/details, not proof VPN works. Windows VPN/WSL interactions depend on mode, client and firewall. Microsoft documents mirrored networking and compatibility issues; no configuration or firewall changes today. Use official troubleshooting.

## 12. Untrusted lab network and defenses

Separate client assessment VM from HTB; patched guest/host/hypervisor, minimal sharing, no sensitive files or real client records, restricted inbound services and protected VPN profiles. Disable unused SSH; if needed key-based authentication and restrictive policies; do not enable password authentication on testing guest. Restrict web servers/interfaces, firewall and port forwards. Follow assigned scope only.
```bash
ss -lntup
```
-l listening; -n numeric; -t TCP; -u UDP; -p process info as permissions permit. 127.0.0.1:5000 generally IPv4 loopback, 0.0.0.0:5000 all IPv4 interfaces; reachability also depends on routing/firewall/virtualization. UniTrack Flask real university records never exposed to training networks. VPN does not replace HTTPS, Flask auth/RBAC or Supabase RLS. Potential private staging/admin access for UniTrack and ProTrack-MX only after approved architecture review; no project change made.

## 13. Troubleshooting

Order: identify correct connection method; check profile/client; logs; tunnel interface, address and MTU; destination route; assigned target service only if necessary. No disable certificate checks or firewall, no blind route/MTU changes.
### Configuration file not found
```bash
pwd
ls -l -- user.ovpn
```
Check directory and actual filename; do not publish profile contents.

### OpenVPN command not found
```bash
command -v openvpn
```
Check client existence; install official supported software only when required.

### Authentication or TLS error
```bash
openvpn --version
date -u
```
Review error, correct current profile, server and clock. Never disable certificate verification.

### Tunnel interface missing
```bash
ip -br addr
ip link show dev tun0
```
Check initialization, permissions and actual interface name.

### Connected but target unreachable
```bash
ip route
ip route get 10.129.25.40
```
Check assigned target status and intended route. Illustrative address, not an assigned target.

### Slow or intermittent connectivity
```bash
ip link show dev tun0
ip route
```
Follow official server, transport and MTU troubleshooting; do not change routes or MTU blindly.
pwd current dir; ls -l long list, -- ends options; date -u UTC; remaining commands above. Official HTB guidance includes current VPN logs, server choice, transport and MTU investigation. If needing support, share sanitized errors and context, never keys. No active testing done.

## 14. References and guides

- [HTB Academy VPN](https://help.hackthebox.com/en/articles/12710285-connecting-to-academy-vpn)
- [Introduction to Lab Access](https://help.hackthebox.com/en/articles/5185687-gs-introduction-to-lab-access)
- [Connection Troubleshooting](https://help.hackthebox.com/en/articles/5185536-t-connection-troubleshooting)
- [Pwnbox](https://help.hackthebox.com/en/articles/5185608-introduction-to-pwnbox)
- [Academy Modules & Paths](https://help.hackthebox.com/en/articles/12741910-academy-modules-paths)
- [OpenVPN Community](https://openvpn.net/community/)
- [OpenVPN 2.7 manual](https://openvpn.net/community-docs/community-articles/openvpn-2-7-manual/)
- [OpenVPN routing](https://openvpn.net/community-docs/setting-up-routing/)
- [Full tunnel routing](https://openvpn.net/community-docs/routing-all-client-traffic--including-web-traffic--through-the-vpn/)
- [WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking)
- [WSL troubleshooting](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
- [Prior Networking module](../07-Introduction-to-Networking/README.md)
- [Prior OpenVPN guide](../07-Introduction-to-Networking/Tools/09-OpenVPN.md)
- [OpenVPN profiles and security](Guides/OpenVPN-Profiles-and-Lab-Connections.md)
- [TUN, TAP and route interpretation](Guides/TUN-TAP-and-VPN-Routing.md)
- [VPN privacy and trust boundaries](Guides/VPN-Privacy-and-Trust.md)
- [Windows, WSL2 and VPN diagnostics](Guides/Windows-WSL2-VPN-Diagnostics.md)
- [Lab workstation security and troubleshooting](Guides/HTB-VPN-Security-and-Troubleshooting.md)

No mandatory questions. Mark Complete & Next and supply Section 5; actual VPN/reward/section completion not claimed.
