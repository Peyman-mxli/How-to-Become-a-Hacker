# Wireless Authentication AAA

| Term | Full name | Function | Identifier | Defense | Example |
|---|---|---|---|---|---|
| WEP | Wired Equivalent Privacy | Obsolete RC4-based wireless protection; weak IV handling and integrity. | 802.11 link layer; no port | Retire; WPA3 or properly configured WPA2/AES-CCMP. | Legacy access point inventory. |
| WPA | Wi-Fi Protected Access | Wireless security family; original WPA commonly used TKIP, WPA2/WPA3 differ. | 802.11; no port | Prefer WPA3 or WPA2/AES-CCMP; disable obsolete modes. | Campus Wi-Fi admission. |
| TKIP | Temporal Key Integrity Protocol | Legacy per-packet key mixing and integrity mechanism based on RC4. | 802.11; no port | Retire TKIP. | Review approved AP configuration. |
| EAP | Extensible Authentication Protocol | Authentication framework, not a single authentication algorithm. | EAPOL on LAN; may be carried by RADIUS | Prefer EAP-TLS and certificate validation where feasible. | Enterprise Wi-Fi login. |
| LEAP | Lightweight Extensible Authentication Protocol | Legacy Cisco password-based EAP method. | EAP method; no dedicated port | Retire; use supported strong EAP methods. | Legacy wireless audit. |
| PEAP | Protected Extensible Authentication Protocol | TLS tunnel for an inner EAP authentication exchange; not the data-plane cipher. | EAP method; no dedicated port | Validate server certificate and inner method; consider EAP-TLS. | Enterprise Wi-Fi authentication. |
| TACACS | Terminal Access Controller Access-Control System | Historical family; modern TACACS+ centralizes network device administration AAA. | TCP 49 TACACS+; distinct from historical TACACS | Protect management path; RFC 8907 body obfuscation is not modern encryption. | Administrator login to router. |

## Practical context

AAA = authentication (identity), authorization (permission), accounting (auditing). 802.1X supplicant communicates EAPOL with authenticator, which often relays EAP over RADIUS to authentication server. RADIUS commonly UDP 1812 authentication and 1813 accounting; not identical to TACACS+. EAP-TLS uses certificates. PEAP requires server certificate validation. WPA3-Personal uses SAE; WPA3-Enterprise uses enterprise authentication. Legacy WEP/TKIP/LEAP should be retired. FreeRADIUS https://freeradius.org/ and Wireshark https://www.wireshark.org/download.html; optional approved Ubuntu package freeradius may start service, no deployment required. Offline filters eapol, eap, radius; no captures supplied. Check certificate trust, method compatibility, system time and authorized AP configuration. UniTrack scanner admission should use strong credentials plus application authorization. No active wireless testing.

## References

- https://www.iana.org/assignments/service-names-port-numbers
- https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
- https://www.rfc-editor.org/rfc/rfc4251
- https://www.rfc-editor.org/rfc/rfc959
- https://www.rfc-editor.org/rfc/rfc5321
- https://www.rfc-editor.org/rfc/rfc9110
- https://www.rfc-editor.org/rfc/rfc7868
- https://www.rfc-editor.org/rfc/rfc9568
- https://www.rfc-editor.org/rfc/rfc8907
- https://www.rfc-editor.org/rfc/rfc7296
- https://www.rfc-editor.org/rfc/rfc2784
- https://www.rfc-editor.org/rfc/rfc9580
- https://www.rfc-editor.org/rfc/rfc3986
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/mbsa-removal-and-guidance
- https://www.rfc-editor.org/rfc/rfc8915
- https://www.rfc-editor.org/rfc/rfc3748
- https://www.rfc-editor.org/rfc/rfc3261
- https://www.rfc-editor.org/rfc/rfc4301
- https://www.rfc-editor.org/rfc/rfc2637
- https://www.rfc-editor.org/rfc/rfc5905
- https://www.rfc-editor.org/rfc/rfc5531
- https://www.wireshark.org/docs/dfref/
