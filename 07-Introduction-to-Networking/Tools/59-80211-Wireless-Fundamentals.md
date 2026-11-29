# IEEE 802.11 wireless fundamentals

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
