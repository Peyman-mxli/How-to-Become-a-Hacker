# OpenVPN profiles and lab connections

[Lesson](../04-Connecting-Using-VPN.md) | [OpenVPN manual](https://openvpn.net/community-docs/community-articles/openvpn-2-7-manual/) | [Academy VPN](https://help.hackthebox.com/en/articles/12710285-connecting-to-academy-vpn). OpenVPN client/server, TLS control channel for authentication and key negotiation, data channel for protected packets. UDP/TCP per issued config. .ovpn may contain private keys, certs and settings: private encrypted approved storage only, never GitHub.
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
Nonworking conceptual profile. client enables mode, dev tun IP interface, proto udp, remote server/port, remote-cert-tls server validates usage, nobind no fixed local port, persist-key/tun retain state across certain restarts, verb 3 verbosity. 1194 conventional not actual HTB port. Use issued profile; never disable TLS validation.
```bash
command -v openvpn
openvpn --version
# Only when assigned private lab requires it:
sudo openvpn --config user.ovpn
```
First two read-only checks; sudo elevated interface/route configuration; --config profile path. Ctrl+C ends foreground session. If absent, official Linux distribution repo and [OpenVPN Community](https://openvpn.net/community/) for supported installation; not required today. Correct Academy profile vs main HTB; Pwnbox managed, Docker endpoints generally no VPN. Use one approved method. No live VPN. Historical log explanations:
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
| <SNIP> | Omitted portion of source log |
| Initialization Sequence Completed | Initialization succeeded; reachability not yet proven |
Initialization success not proof of every route/service; old versions are historical, not recommendations. Do not enable legacy compression. For UniTrack/ProTrack-MX potential approved management network; no deployment or changes.