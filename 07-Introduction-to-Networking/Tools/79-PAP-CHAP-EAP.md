# PAP, CHAP, EAP and enterprise authentication
## PAP, CHAP, EAP, LEAP and PEAP
PAP (RFC 1334) used in PPP sends username/password in cleartext at PAP layer; surrounding encrypted tunnel could protect transport but PAP itself does not. Two-message request/ack or reject. CHAP (RFC 1994) challenge-response: authenticator challenge, peer response derived from shared secret/challenge (historical MD5 with identifier), success/failure. Password not directly sent; not modern strong authentication, weak secrets vulnerable to guessing, not inherently mutual authentication or data encryption. MS-CHAPv2 distinct historical Microsoft method with DES-based weaknesses; retire legacy standalone usage. 
```mermaid
sequenceDiagram
 A->>P: Challenge
 P->>A: Challenge response
 A-->>P: Success or failure
```
EAP (RFC 3748) framework negotiates authentication methods, not data cipher. EAPOL carries EAP over LAN; 802.1X roles supplicant, authenticator, authentication server (often RADIUS UDP 1812/1813). LEAP historical Cisco EAP method, weak password-based challenge-response and historical WEP/RC4 deployments; LEAP is not itself a generic RC4 data encryption protocol and should not be characterized as exchanging encrypted/unencrypted MSCHAPv2 hashes. PEAP establishes TLS tunnel to EAP server using server certificate; inner method often EAP-MSCHAPv2 (challenge-response, not simply sending password hash), other supported methods depend on implementation. Validate expected server name and trusted CA; weak inner methods and misconfigured validation create risks. 3DES is obsolete, not recommended as stronger modern option. EAP-TLS uses typically mutual certificate authentication, key derivation, RFC 9190 TLS 1.3; prefer for managed enterprise endpoints when practical. Not all PEAP deployments replaced; depends on organization. LEAP/PEAP/EAP-TLS used for network admission, EAP methods may be supported in VPN (e.g. IKEv2 EAP); SSH/HTTPS protect application/remote management, not equivalent to 802.1X admission. 
```mermaid
flowchart LR
 C[Supplicant] -->|EAPOL| A[AP / switch authenticator]
 A -->|RADIUS carrying EAP| R[Authentication server]
 R -->|Accept or reject| A
```
| Method | Identity proof | Recommendation |
|---|---|---|
| LEAP | Legacy password challenge-response | Retire |
| PEAP | Server TLS certificate + inner method | Validate certificate; migrate weak inner methods |
| EAP-TLS | Typically mutual certificates | Preferred managed enterprise choice |
## Official references
- [Kerberos RFC 4120](https://www.rfc-editor.org/rfc/rfc4120), [SRP RFC 5054](https://www.rfc-editor.org/rfc/rfc5054)
- [TLS 1.3 RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [SSL prohibition RFC 7568](https://www.rfc-editor.org/rfc/rfc7568), [TLS deprecation RFC 8996](https://www.rfc-editor.org/rfc/rfc8996), [SSH RFC 4251](https://www.rfc-editor.org/rfc/rfc4251), [PKI RFC 5280](https://www.rfc-editor.org/rfc/rfc5280)
- [OAuth security BCP RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), [PKCE RFC 7636](https://www.rfc-editor.org/rfc/rfc7636), [OIDC Core](https://openid.net/specs/openid-connect-core-1_0.html), [SAML OASIS](https://www.oasis-open.org/standards/#samlv2.0)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [FIDO](https://fidoalliance.org/fido2/), [WebAuthn](https://www.w3.org/TR/webauthn-2/), [TOTP RFC 6238](https://www.rfc-editor.org/rfc/rfc6238)
- [PAP RFC 1334](https://www.rfc-editor.org/rfc/rfc1334), [CHAP RFC 1994](https://www.rfc-editor.org/rfc/rfc1994), [EAP RFC 3748](https://www.rfc-editor.org/rfc/rfc3748), [EAP-TLS RFC 9190](https://www.rfc-editor.org/rfc/rfc9190)
- [MIT Kerberos](https://web.mit.edu/kerberos/), [Keycloak](https://www.keycloak.org/), [FreeRADIUS](https://freeradius.org/), [Wireshark](https://www.wireshark.org/download.html), [OpenSSH](https://www.openssh.com/), [OpenSSL](https://www.openssl.org/)
