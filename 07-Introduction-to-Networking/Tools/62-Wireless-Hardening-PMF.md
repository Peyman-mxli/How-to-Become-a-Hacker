# Wireless hardening and Protected Management Frames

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
