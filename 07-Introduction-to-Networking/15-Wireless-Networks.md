# Section 15 — Wireless Networks

Source: learner-supplied [HTB Academy Introduction to Networking](https://academy.hackthebox.com/course/preview/introduction-to-networking), Section 15. Independent English explanations and explicit corrections to historical source claims. No mandatory questions; +10 displayed, platform completion not confirmed.

## Wireless fundamentals and IEEE 802.11
Wireless network adapters modulate RF signals and recover data from received signals. WLAN Wi-Fi covers local areas, WPAN Bluetooth nearby devices, WWAN cellular 3G/4G LTE/5G wide-area service. Range depends on transmit power, antennas, obstacles, noise, interference, receiver sensitivity and regulatory limits. 2.4 GHz generally propagates farther and penetrates obstacles better than higher frequencies; 5 GHz often offers more channel capacity; 6 GHz provides additional spectrum where allowed and supported. No fixed range or speed guarantee. Historical spread spectrum and modern OFDM/OFDMA, forward error correction and retransmission support reliability; interference remains possible. Access point (AP/WAP) normally bridges wireless clients to wired LAN, while a home router often combines AP, switch, router, NAT and firewall. AP is not inherently the IP default gateway. IEEE 802.11 defines WLAN MAC/PHY behavior.
```mermaid
flowchart TD
 I[Internet] --> R[Router and firewall]
 R --> S[Wired switch]
 S --> A[Wireless access point]
 A -. RF .-> L[Laptop]
 A -. RF .-> P[Phone]
 A -. RF .-> T[Tablet]
```
Wi-Fi generally shares airtime with CSMA/CA (carrier sense multiple access with collision avoidance): sense medium, defer/back off, transmit if appropriate, receive acknowledgment when applicable. AP does not grant every transmission; RTS/CTS is optional; modern scheduled OFDMA may coordinate resource allocation. Different from wired full-duplex Ethernet. Signal RSSI in dBm more negative usually weaker; SNR = signal minus noise in dB. Original illustrative example -60 dBm signal and -92 dBm noise yields 32 dB SNR; not observed, no universal quality threshold. Channel overlap, walls and competing traffic affect performance. Channel allocations and power rules vary by country; use correct regional settings.
## Wi-Fi connection and association
SSID = Service Set Identifier (network name, up to 32 octets); BSSID identifies a basic service set, commonly an AP radio's MAC-like address; several BSSIDs can share one SSID. MAC address identifies an interface on link but may be randomized. Management frames carry discovery and association information; supported rates, channel/capability information and RSN security information elements depend on frame and amendment. The source's list includes MAC, SSID, supported data rates, channels, WPA2/WPA3 support; not all are mandatory in every association request. Security negotiation uses advertised capabilities, not a plaintext Wi-Fi password in an association frame.
```mermaid
sequenceDiagram
 participant C as Client
 participant A as AP
 C->>A: Discover via beacons or probes
 C->>A: 802.11 authentication (mode dependent)
 C->>A: Association request
 A-->>C: Association response
 C->>A: Security/key establishment (mode dependent)
 Note over C,A: Controlled data access
 C->>A: IP configuration, e.g. DHCP
```
Simplified WPA2-Personal example: discovery, Open System 802.11 authentication (not proof of password), association, four-way EAPOL-Key handshake derives/installs session keys using PMK, then IP configuration (DHCP or static). WPA3-Personal SAE authentication occurs before association; enterprise EAP normally follows association. DHCPv4 UDP 67/68, IPv6 RA/SLAAC/DHCPv6 as applicable. SSID hiding suppresses name in beacon, not beacon transmission; name may appear in other management frames (association/probe exchanges). Hidden networks are not a confidentiality control and can create privacy/usability issues. Authentication frames are not universally where SSID appears. See Cisco 802.11 fundamentals.

## Historical WEP and challenge-response
WEP = Wired Equivalent Privacy. Deprecated RC4 stream cipher construction with 24-bit public IV and shared secret. WEP-40 (marketed 64-bit) has 40-bit secret + 24-bit IV. WEP-104 (marketed 128-bit) has 104-bit secret + 24-bit IV, NOT 80-bit secret. The IV is transmitted in the frame; 2^24 = 16,777,216 possible values, reuse is possible, especially over busy networks. Trying all IVs alone does not reveal secret key or decrypt arbitrary packets. Weak key scheduling, IV reuse and noncryptographic integrity make WEP fundamentally unsafe. Longer key does not repair design. WEP supported Open System and Shared Key authentication; not all WEP networks used shared-key authentication.
```mermaid
sequenceDiagram
 C->>A: Shared-key authentication request
 A-->>C: Authentication challenge
 C->>A: Protected challenge response
 A-->>C: Authentication status
 Note over C,A: Association follows successful authentication
```
Historical four-message shared-key authentication uses authentication management frames, not association challenge frames as source suggests. AP supplies challenge; client returns it protected with WEP; AP verifies and returns status. It is not secure by modern standards. No active WEP attack or credential recovery exercise.
## CRC and integrity
CRC = cyclic redundancy check, error detection not cryptographic integrity. WEP computes CRC-32 integrity check value (ICV) over plaintext, appends ICV and encrypts both with RC4; the IV and key identifier are transmitted separately. Ethernet/802.11 frame FCS detects accidental errors over frame data, separate from WEP ICV. CRC is not proof of authenticity, nor does knowing CRC alone decrypt a packet or uniquely determine plaintext. WEP's linear integrity mechanism does not protect against intentional tampering. Receiver may discard corrupt frame; link retries depend on acknowledgment behavior; no guarantee of retransmission or error-free delivery. Original offline Python demonstration: import zlib; print(f"{zlib.crc32(b'123456789'):08x}") -> cbf43926. CRC is an error check, not a password hash, encryption or MAC (message authentication code). Never implement WEP in production.

## WPA, WPA2, WPA3 and access control
WPA = Wi-Fi Protected Access, family of security certifications. Original WPA typically TKIP/RC4 transitional mode; WPA2 normally AES-CCMP (128-bit AES common); WPA3-Personal uses SAE (Simultaneous Authentication of Equals), modern ciphers and mandatory PMF; WPA3-Enterprise supports enterprise authentication, with additional 192-bit security mode where appropriate. WPA2 can support PMF, optional or required depending configuration; use required where compatible. Cipher choices depend on mode/capabilities, not key length alone. No protocol guarantees absolute security. Retire WEP and WPA/TKIP, prefer WPA3 or securely configured WPA2-AES when required. Avoid unnecessary transition/legacy modes. Personal uses shared passphrase/PSK (WPA2) or SAE password authentication (WPA3); Enterprise uses 802.1X/EAP, normally RADIUS, individual credentials/certificates. Encryption protects wireless link, not entire internet path; HTTPS/TLS and app authorization still needed. Access control determines who joins; firewall governs permitted traffic, including IPv4/IPv6, guest isolation and segmentation. MAC filtering only supplementary inventory/policy, not strong authentication (addresses may change or be impersonated).
## EAP, LEAP, PEAP and EAP-TLS
EAP (Extensible Authentication Protocol) is framework, not data encryption algorithm. LEAP (Lightweight EAP) is legacy Cisco password-based challenge-response method vulnerable to password attacks; retire it, not simply a shared WEP key. PEAP (Protected EAP) creates TLS tunnel between client and EAP authentication server (AP normally relays); server certificate validation is crucial; inner method authenticates client. EAP-TLS uses TLS and typically mutual certificate authentication, deriving keying material for wireless session protection; it does not encrypt all application traffic itself. PKI certificate trust, identity matching, expiration, revocation and secure enrollment matter. EAPOL = EAP over LAN; 802.1X supplicant (client), authenticator (AP), authentication server (typically RADIUS). RADIUS UDP 1812 auth, 1813 accounting common; protect backend transport; TLS-based RADIUS variants exist. EAP-TLS 1.3 RFC 9190.
```mermaid
flowchart LR
 C[Supplicant with certificate] -->|EAPOL| A[AP authenticator]
 A -->|RADIUS carries EAP| R[EAP server]
 R --> P[PKI trust and policy]
 R -->|Accept or reject| A
 A -->|Controlled access| C
```
Example: authorized scanner certificate validated by enterprise service, AP grants scanner VLAN based on policy, app still requires device/user authorization. Certificate mismatch/expiry, unsupported method or time drift can cause authentication failure. Check trusted CA and expected server name; never bypass validation. 
## TACACS+
Terminal Access Controller Access-Control System Plus: network-device administration AAA (authentication, authorization, accounting). Common TCP 49. Normally use RADIUS for Wi-Fi client access and TACACS+ for administrator access to switches/routers/APs, not interchangeable by default. Legacy RFC 8907 packet body obfuscation (header visible) lacks meaningful integrity/privacy/replay protection, not full-packet encryption. RFC 9887 specifies TACACS+ over TLS 1.3 and replaces legacy obfuscation when using TLS. Verify vendor support; protect management paths and use authenticated secure transport. IPsec can protect traffic at network layer; obsolete SSL not recommended. No claim that ordinary TACACS+ automatically uses TLS.
```mermaid
flowchart LR
 U[Wi-Fi client] --> A[AP]
 A --> R[RADIUS client authentication]
 D[Network administrator] --> M[Management interface]
 M --> T[TACACS+ device administration]
```

## Disassociation and wireless hardening
Disassociation management frames terminate association; deauthentication terminates authentication state, different events. Legitimate causes include roaming, inactivity, administrative policy and network issues. Forged management frames can disrupt connectivity where protection is absent; repeated disconnects can be availability incidents and may expose users to other risks upon reconnection. No instructions for transmitting disruptive frames, capturing credentials or intercepting third-party traffic. PMF (Protected Management Frames, IEEE 802.11w integrated into modern 802.11) protects applicable robust management frames after key establishment, including disassociation and deauthentication. WPA3 requires PMF; WPA2 supports it. PMF does not prevent all radio interference, jamming, pre-association or availability problems. Investigate authorized AP logs, reason codes, signal, roaming, client drivers, interference and patterns; a disconnect alone is not evidence of attack.
```mermaid
flowchart TD
 D[Repeated disconnects] --> L[Review authorized AP logs]
 L --> C[Check roaming, signal, interference and policy]
 C --> P[Verify PMF and security configuration]
 P --> I[Escalate supported evidence]
```
Hardening priorities: WPA3 where supported; WPA2 AES-CCMP only where necessary; disable WEP/TKIP, unnecessary WPS and old protocols; strong unique passphrases or enterprise EAP-TLS; PMF required where feasible; supported firmware, secure administrator credentials, restrict management network, disable unnecessary remote admin; guest/IoT separation with VLAN and firewall policies including IPv6; monitor logs; certificate validation, rotation and revocation; backups and approved change plans. SSID hiding and MAC filtering are weak supplemental controls, not security boundaries. Firewalls do not stop all wireless layer attacks. No actual changes made.
## Local diagnostics and tools
Windows PowerShell (read-only):
```powershell
netsh wlan show interfaces
netsh wlan show drivers
Get-NetAdapter | Select-Object Name,Status,LinkSpeed
```
Interfaces displays current wireless interface/link information if permitted; drivers lists capabilities; LinkSpeed negotiated link rate, not Internet throughput. Do not publish real SSID/BSSID. Ubuntu native Linux:
```bash
ip -br link
iw dev
iw dev wlan0 link
```
-br compact, iw dev lists wireless interfaces, link displays current association; wlan0 placeholder. WSL2 commonly exposes virtual Ethernet, not direct Wi-Fi radio; no requirement to install tools or change adapter mode. Free tools: [iw](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw.html), [Wireshark](https://www.wireshark.org/download.html), [FreeRADIUS](https://freeradius.org/), [hostapd](https://w1.fi/hostapd/). Optional Ubuntu package iw if supported and needed, no installation today. Existing authorized capture only: Wireshark wlan, eapol, eap, radius, wlan.fc.type_subtype == 0x0000 (association request), 0x0008 (beacon), 0x000a (disassociation), 0x000c (deauthentication) as separate full filter expressions. TShark: tshark -r example.pcapng -Y "eapol" -n; -r existing file, -Y display filter, -n no name resolution. File placeholder, not provided. No monitoring mode or live capture required. Ordinary Ethernet capture may not contain 802.11 management frames.
## Project application
Conceptual UniTrack campus deployment: separate students/guest, QR scanners, admins and services; enterprise EAP-TLS for managed devices, guest isolation, WPA3/PMF where supported, separate management VLAN with AAA, HTTPS API and QR validation, private DB, logging and firewall rules for both IP families. ProTrack-MX uses authenticated HTTPS and Supabase RLS independent of Wi-Fi; wireless admission is not application authorization. No verified deployment changes or vulnerabilities.
```mermaid
flowchart TD
 S[Students/guest SSID] --> F[Firewall and VLAN policy]
 Q[Managed scanners EAP-TLS] --> F
 A[Admin SSID] --> F
 F --> H[HTTPS UniTrack API]
 H --> D[Private DB]
 M[Management network] --> T[Admin AAA and logs]
```

## Visual and interactive resources
![Wireless visual atlas](Assets/15-Wireless-Networks-Visual-Atlas.svg)
[Original atlas](Assets/15-Wireless-Networks-Visual-Atlas.svg) — eight panels. [Offline companion](Assets/15-Wireless-Networks-Interactive.html) — connection sequence, security mode comparison and hardening checklist (three views). Download and open locally, no network requests. Independent visual recreations, not pixel-identical chat exports.
## Technical guides
- [802.11 wireless fundamentals](Tools/59-80211-Wireless-Fundamentals.md)
- [WEP, WPA and wireless encryption](Tools/60-WEP-WPA-Wireless-Encryption.md)
- [Enterprise Wi-Fi authentication](Tools/61-Enterprise-WiFi-EAP-TLS.md)
- [Wireless hardening and PMF](Tools/62-Wireless-Hardening-PMF.md)
## Official references
- [IEEE 802.11 working group](https://www.ieee802.org/11/)
- [NIST WLAN guidance SP 800-153](https://csrc.nist.gov/pubs/sp/800/153/final)
- [NIST historical 802.11i guide SP 800-97](https://csrc.nist.gov/pubs/sp/800/97/final) (historical, not current configuration baseline)
- [Cisco 802.11 wireless fundamentals](https://www.cisco.com/c/en/us/support/docs/wireless-mobility/80211/200527-Fundamentals-of-802-11-Wireless-Sniffing.html)
- [Cisco WLAN security and PMF](https://www.cisco.com/c/en/us/td/docs/wireless/controller/8-10/config-guide/b_cg810/wlan_security.html)
- [RFC 3748 EAP](https://www.rfc-editor.org/rfc/rfc3748)
- [RFC 9190 EAP-TLS 1.3](https://www.rfc-editor.org/rfc/rfc9190)
- [RFC 8907 TACACS+](https://www.rfc-editor.org/rfc/rfc8907)
- [RFC 9887 TACACS+ over TLS 1.3](https://www.rfc-editor.org/rfc/rfc9887)
- [Wireshark WLAN fields](https://www.wireshark.org/docs/dfref/w/wlan.html)

## Checkpoint
All supplied concepts covered, technical corrections explicitly labeled. No required exercise, installation, live capture or attack. Await Mark Complete & Next and Section 16.
