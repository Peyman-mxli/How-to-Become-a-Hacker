# Enterprise Wi-Fi, EAP-TLS and AAA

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

FreeRADIUS and hostapd are free/open-source implementations: https://freeradius.org/ and https://w1.fi/hostapd/. No deployment required. Review approved configuration, certificates and logs; no passwords, private keys or actual captures published.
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
