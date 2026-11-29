# 20 — Common Pitfalls

Independent educational notes based on HTB Academy Getting Started Section 20/23. No mandatory question, lab or flag. Historical network addresses and access rules are examples, not verified current settings.

![Troubleshooting atlas](Assets/20-Common-Pitfalls.svg)

[Offline troubleshooting selector](Assets/20-Common-Pitfalls-Interactive.html) — download and open locally.

## 1. VPN issues

Work through connection status, interface addressing, routing, gateway reachability and the assigned destination in order. The source starts OpenVPN with an existing authorized profile:

```bash
sudo openvpn ./htb.ovpn
```

Initialization Sequence Completed indicates successful initialization, not guaranteed reachability of every destination. Keep the process running while connected. Do not publish the profile or its embedded credentials.

```bash
ip -4 a show tun0
ip -br addr
ip route
```

ip -4 restricts output to IPv4; a is address; show displays a named interface; tun0 is a conventional tunnel name, not universal. The supplied interface flags are POINTOPOINT, MULTICAST, NOARP, UP and LOWER_UP. state UNKNOWN can be normal for virtual interfaces. The source shows an example /23 address. An assigned address alone does not establish end-to-end connectivity.

The source uses sudo netstat -rn (-r routing table, -n numeric output). ip route is a modern alternative and ordinarily does not require sudo. Source example routes: default 0.0.0.0/0 via Ethernet; 10.10.14.0/23 directly on tun0; 10.129.0.0/16 via VPN gateway 10.10.14.1; a local LAN route via eth0. The earlier interface example uses a different illustrative subnet; do not combine these transcripts as a single actual configuration.

```bash
ping -c 4 10.10.14.1
```

Use the actual assigned VPN gateway; the address above is the lesson's historical example. -c limits requests. The source reports four replies, 0% loss, about 111 ms average RTT. TTL is time to live and RTT is round-trip time. ICMP may be filtered, so failed ping alone is inconclusive. Do not scan unrelated VPN hosts: network reachability is not authorization.

## 2. Device and region issues

The lesson warns about simultaneous use of a VPN profile on two devices, for example Pwnbox plus Parrot VM or switching from Parrot to Windows. Disconnect an unused session before reconnecting if there is a conflict. The exact current concurrent-session entitlement is not verified.

The source names Europe, USA, Australia and Singapore regions and an older Labs > OpenVPN region selector. It describes 1–3 free servers per region and VIP servers with less traffic; these are historical descriptions, not current pricing, performance or access guarantees. From Mexicali, a nearby US/West region if available is a reasonable first candidate; measure latency rather than assume geographic proximity always wins. No account changes made. [HTB Help Center](https://help.hackthebox.com/).

### WSL2 considerations

If OpenVPN runs inside Ubuntu WSL2, inspect interfaces and routes inside the same distro. If the VPN runs in Windows, a tun0 interface may not appear in WSL; Windows and Linux networking depend on WSL networking mode and VPN software. Inspect Windows using PowerShell Get-NetIPConfiguration and Get-NetRoute, and WSL using ip -br addr and ip route. Check where the VPN is actually connected before changing settings. No new installation or network changes needed for this section.

## 3. Burp Suite proxy issues

A browser configured to use a local intercepting proxy sends requests through Burp. Intercept On may pause requests until forwarded or dropped; Intercept Off continues proxying without pausing them. If Burp is closed but the browser still points to its listener, requests may fail.

| Symptom | Likely check |
|---|---|
| Browser waits, Burp running | Proxy > Intercept status and queued request |
| Browser fails, Burp closed | Browser proxy or FoxyProxy setting |
| Only HTTPS fails | Certificate trust in the intended testing browser |
| Only certain sites fail | Scope, routing and proxy exclusions |

The supplied Firefox FoxyProxy example uses Turn Off. Without an extension, inspect Firefox Settings > General > Network Settings > Settings and restore the intended proxy configuration (No proxy for a direct-connection setup; system proxy if required by your network). Use a dedicated testing browser/profile. Do not disable certificate verification globally or remove required organizational proxy settings. Burp Community is sufficient for learning these concepts; no download required. [Burp Community](https://portswigger.net/burp/communitydownload) · [Proxy documentation](https://portswigger.net/burp/documentation/desktop/tools/proxy).

## 4. SSH key and password troubleshooting

The lesson shows ssh-keygen generating an RSA keypair in ~/.ssh/id_rsa with a corresponding .pub file, a SHA256 fingerprint and randomart. The default algorithm and filename vary across OpenSSH versions. A public key can be shared with an authorized server; a private key must remain secret. A key passphrase protects the private key locally and differs from the remote account password.

Independent optional example for a new key, avoiding replacement of existing default keys:

```bash
mkdir -p ~/.ssh
ssh-keygen -t ed25519 -f ~/.ssh/htb-demo-key -C "htb-study"
ssh-keygen -lf ~/.ssh/htb-demo-key.pub
```

Choose a strong passphrase and do not overwrite an existing key if prompted. -t selects type; -f specifies filename; -C sets a comment; -l displays fingerprint. The .pub file is public, while htb-demo-key is private. If rotating keys, install the new public key through an authorized process, test access before revoking the old key, and coordinate recovery. Merely generating a new key does not change the remote password or authorize it on a server. For an existing private key, ssh-keygen -p changes the key passphrase, not the remote account password. Diagnose DNS, routes, service status, username, host identity, and permitted authentication before rotating keys. Do not blindly remove known_hosts entries or accept changed fingerprints.

Safe local inspections: ls -ld ~/.ssh ; ssh -V ; ssh-keygen -lf PATH_TO_PUBLIC_KEY. No keys generated, rotated or copied by assistant. [OpenSSH keygen manual](https://man.openbsd.org/ssh-keygen).

## 5. Repeatable troubleshooting

Start with symptoms; change one variable at a time; record observed output; preserve working settings and rollback options. For UniTrack and ProTrack-MX, distinguish local development routing, browser proxy settings, TLS trust and deployment credentials. No project or account changes made.

[VPN and WSL2 troubleshooting](Guides/VPN-and-WSL2-Troubleshooting.md) · [Burp and Firefox proxy troubleshooting](Guides/Burp-and-Firefox-Proxy-Troubleshooting.md) · [SSH key lifecycle](Guides/SSH-Key-Lifecycle-and-Troubleshooting.md)

## Questions and Answers

No mandatory questions, answers, flags or required practical exercises appear in Section 20. Optional diagnostic examples are for authorized environments only. No software installation, purchase, VPN connection, key generation or account change performed. Original framed diagrams and offline selector included; browser functionality and current HTB access rules not independently verified. Next: Mark Complete & Next and Section 21.
