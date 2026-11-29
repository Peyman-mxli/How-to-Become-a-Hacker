# WEP, WPA and wireless encryption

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
