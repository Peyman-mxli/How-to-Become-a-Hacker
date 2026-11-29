# Section 19 — Authentication Protocols

Source: learner-supplied [HTB Academy Introduction to Networking](https://academy.hackthebox.com/course/preview/introduction-to-networking), Section 19. Independent English explanation covering all 19 entries, explicit corrections and additional professional context. No mandatory question; +10 displayed, not confirmed earned.

## Identity and AAA
Identification claims identity; authentication verifies identity; authorization determines allowed actions; accounting records activities. UniTrack example: student ID, password verification, role checks, entry/exit logs. Valid login never grants automatic administrator rights. Authentication does not itself ensure confidentiality or authorization.
```mermaid
flowchart TD
 I[Identification] --> A[Authentication]
 A --> Z[Authorization]
 Z --> L[Accounting and audit]
```

| Source entry | Full name or classification | Main purpose |
|---|---|---|
| Kerberos | Ticket-based protocol | Domain and service authentication |
| SRP | Secure Remote Password | Password-authenticated key agreement |
| SSL | Secure Sockets Layer | Obsolete transport security |
| TLS | Transport Layer Security | Authenticated secure channel |
| OAuth | Open authorization framework | Delegated API access |
| OpenID | Federated authentication | Historical OpenID; modern OpenID Connect |
| SAML | Security Assertion Markup Language | XML identity federation |
| 2FA | Two-factor authentication | Two distinct factor categories |
| FIDO | Fast Identity Online | Public-key authentication standards |
| PKI | Public Key Infrastructure | Certificate issuance, trust and lifecycle |
| SSO | Single sign-on | Shared sign-in across applications |
| MFA | Multifactor authentication | Two or more distinct factor categories |
| PAP | Password Authentication Protocol | Legacy plaintext PPP authentication |
| CHAP | Challenge-Handshake Authentication Protocol | Legacy challenge response |
| EAP | Extensible Authentication Protocol | Authentication framework |
| SSH | Secure Shell | Encrypted remote administration and authentication |
| HTTPS | HTTP over TLS | Protected web communication |
| LEAP | Lightweight EAP | Legacy Cisco wireless method |
| PEAP | Protected EAP | TLS-tunneled inner authentication |
## Kerberos
Kerberos v5 (RFC 4120) uses a trusted Key Distribution Center (KDC), comprising Authentication Service (AS) and Ticket Granting Service (TGS). Principal is named identity; realm is administrative security domain (often AD domain); SPN identifies a service instance in AD. Typically TCP/UDP 88, password change 464. Client authenticates to AS (often preauthentication with long-term key, or PKINIT), receives Ticket Granting Ticket (TGT) encrypted for TGS and client-accessible session key. Client presents TGT plus authenticator to TGS for a particular service ticket; receives service ticket encrypted for target service and session key. Presents service ticket and fresh authenticator to service; optional mutual authentication AP-REP. Password is not sent to every service. Tickets expire; timestamps, replay cache, time synchronization, DNS and service identity matter. KDC is a critical trust boundary. Authentication alone does not decide resource access. AD commonly adds authorization data such as PAC; service enforces permissions. Defensive risks: stolen tickets, weak service-account credentials, legacy encryption, privileged KDC compromise; use managed service accounts where supported, strong keys, approved AES configurations, restricted domain admin, monitor authorized authentication events. No ticket theft or cracking instructions.
```mermaid
sequenceDiagram
 C->>AS: AS-REQ with preauthentication
 AS-->>C: AS-REP (TGT + session key material)
 C->>TGS: TGS-REQ (TGT + authenticator + service)
 TGS-->>C: TGS-REP (service ticket + session key material)
 C->>S: AP-REQ (service ticket + authenticator)
 S-->>C: AP-REP if mutual authentication requested
```
Example fictional realm EXAMPLE.TEST; user alice requests HTTP/app.example.test service. TGT is not the service ticket, and neither is a plaintext password. 
## SRP
Secure Remote Password (RFC 2945 historical, RFC 5054 TLS-SRP) is an augmented PAKE (password-authenticated key exchange). Registration provisions salt and password-derived verifier through secure process. Login exchanges public ephemeral values and proofs; both derive shared key material and verify possession of correct password-related material without sending password itself. Unlike ordinary password hashing login, PAKE establishes authenticated shared key material. Proper parameters, implementation, identity binding and validation matter. Stolen verifier can still enable offline password guessing; weak passwords, compromised endpoints and malicious enrollment remain risks. TLS-SRP RFC 5054 relates to older TLS; not an ordinary TLS 1.3 cipher suite. No custom implementation or credential attack. 
```mermaid
sequenceDiagram
 C->>S: Identity and ephemeral public value
 S-->>C: Salt and ephemeral public value
 Note over C,S: Derive shared secret using password/verifier
 C->>S: Client proof
 S-->>C: Server proof
```
## SSL, TLS, HTTPS and SSH
SSL is obsolete (SSL 3.0 prohibited RFC 7568); TLS 1.0/1.1 deprecated RFC 8996; use properly configured TLS 1.2 or 1.3. TLS 1.3 RFC 9846 supersedes RFC 8446. TLS authenticates server normally via certificate, may authenticate client via mTLS or PSK; encryption and integrity protect data between TLS endpoints. HTTPS is HTTP over TLS (HTTP/3 uses QUIC with TLS 1.3); commonly TCP 443 or UDP 443 for HTTP/3. Server certificate checks include chain/trust anchor, hostname, validity, policy; certificate revocation behavior varies. TLS protects transmission not application logic, stored data, malicious endpoints or all metadata. Never ignore cert errors. SSH (RFC 4251 architecture) is independent of SSL/TLS; own transport, server host-key authentication, user authentication, channels. Common TCP 22. SSH host keys verified via known_hosts/trusted SSH CA; user public key authentication proves private key possession, not sending private key. Password authentication also possible; prefer approved key-based auth and MFA where appropriate. SSH/SFTP/SCP (modern scp commonly SFTP backend) not HTTPS. SSH can use SSH certificates distinct from ordinary X.509 TLS PKI. Source correction: SSH does NOT rely on TLS by default, and physical connectivity does not automatically enable TLS. 
```mermaid
sequenceDiagram
 C->>S: TLS handshake and key shares
 S-->>C: Certificate and transcript signature
 Note over C: Validate identity and trust
 C->>S: Encrypted HTTP login
 S-->>C: Encrypted response
```
```mermaid
sequenceDiagram
 C->>S: SSH transport negotiation
 S-->>C: Host key and signed exchange
 Note over C: Verify known host / trusted CA
 C->>S: User authentication
 S-->>C: Authorized encrypted channel
```
## PKI
Public Key Infrastructure includes CA (certificate authority), registration/identity checks, end-entity certificates, private keys, trust stores, renewal and revocation. A CA signs a certificate binding a public key to identity according to policy; private key remains with owner. Root CA trust anchor, intermediate CA, leaf server certificate; chain validation is distinct from hostname matching and proof of key possession. CRL and OCSP can support revocation checking. TLS certificates do not encrypt traffic by themselves; handshake and traffic keys do. PKI also supports EAP-TLS, signed software, documents and mTLS. 
```mermaid
flowchart TD
 R[Trusted root CA] --> I[Intermediate CA]
 I --> L[Leaf certificate]
 L --> V[Client validates trust and identity]
```
## OAuth 2.0, OpenID Connect, SAML and SSO
OAuth 2.0 is delegated authorization, not login by itself. Resource owner, client, authorization server, resource server. Example fictional calendar app asks user for read-only calendar access without obtaining user's password. Scope limits delegated rights, access token presented to resource server; refresh token may renew access subject to policy. Access tokens can be opaque or JWT; do not assume all are JWT. Authorization code flow with PKCE: client creates unique verifier/challenge; browser redirected to authorization server; user signs in/consents; code returned to registered redirect URI; client exchanges code with verifier; API validates access token and scopes. RFC 9700 modern BCP: use code flow/PKCE, exact redirect URI matching, transaction binding, avoid implicit flow and resource owner password grant (must not use latter); protect secrets, use short-lived tokens and suitable refresh-token rotation/sender constraints. State binds request to callback as appropriate; PKCE prevents misuse of intercepted/injected code, not an all-purpose CSRF defense; nonce binds OIDC ID token to request. Never log real tokens. OAuth client secrets are not safe in frontend public clients. 
```mermaid
sequenceDiagram
 U->>C: Request delegated access
 C->>AS: Authorization request + PKCE challenge via browser
 AS-->>C: Authorization code via registered redirect
 C->>AS: Code + verifier
 AS-->>C: Access token
 C->>API: Access token
 API-->>C: Permitted resource
```
OpenID original 2.0 is historical decentralized login; OpenID Connect (OIDC) adds identity layer to OAuth 2.0. ID token (JWT) conveys authentication claims, access token intended for API, refresh token for renewal. Validate ID token signature (trusted issuer keys, allowed algorithms), iss, aud, exp, nonce when sent and other required claims; use sub + issuer as stable identity, not unverified email alone. Never substitute ID token for API token indiscriminately. JWT base64url encoding is not encryption; signed JWT claims readable. SAML 2.0 XML federation: IdP (identity provider) authenticates, SP (service provider) receives assertion via browser, verifies signature using trusted metadata, issuer, audience, recipient/destination, time conditions, InResponseTo where applicable and replay protection; creates session. Assertion can be signed and optionally encrypted; XML signature validation must bind exact consumed element, use vetted library, no ad hoc parsing. 
```mermaid
sequenceDiagram
 U->>SP: Request protected application
 SP->>IdP: Authentication request via browser
 IdP-->>SP: SAML response via browser
 Note over SP: Validate assertion and policy
 SP-->>U: Local session
```
SSO is an architecture, not protocol; Kerberos, OIDC or SAML can enable SSO. Multiple apps rely on centralized authentication but maintain their own authorization and sessions; logout/revocation propagation depends on implementation. SSO increases convenience and central control but IdP compromise affects many services. Protect IdP with MFA, least privilege, monitoring and recovery. 
| Technology | Primary role | Typical artifact |
|---|---|---|
| OAuth | API delegation | Access token |
| OIDC | Authentication | ID token |
| SAML | Federation | XML assertion |
| Kerberos | Service authentication | Ticket |
| SSO | Shared login architecture | App sessions |
## MFA, 2FA, FIDO and passkeys
Factors: knowledge (password/PIN), possession (authenticator device), inherence (biometric). Two passwords are not two factors. 2FA exactly two distinct factors; MFA at least two. TOTP time-based OTP (RFC 6238) generated from shared seed and time; server verifies with limited clock window, rate limits and replay protection. SMS risks include SIM swap and interception; TOTP can be phished; push approval fatigue; recovery is part of security. Biometric usually unlocks local authenticator and is not a remote reusable secret. FIDO Alliance develops standards; FIDO2 combines W3C WebAuthn and FIDO CTAP. Passkeys public-key credentials scoped to relying party; registration generates credential key pair, server stores public key and credential ID, private key remains in authenticator/sync ecosystem as applicable. Login server sends fresh challenge; browser/authenticator binds response to RP ID/origin and signs authenticator data plus client data hash; server validates signature, challenge, origin, RP ID hash, flags, credential and policy. User verification PIN/biometric may make credential multifactor; not every passkey configuration automatically meets all assurance requirements. Passkeys resist ordinary credential phishing through origin/RP binding; compromised endpoints, unsafe account recovery and session theft remain possible. No actual credential creation. NIST SP 800-63B-4 distinguishes phishing resistance and assurance levels.
```mermaid
sequenceDiagram
 S->>C: Fresh challenge
 C->>A: RP-bound WebAuthn request
 Note over A: Local user verification where required
 A-->>C: Signed assertion
 C->>S: Assertion and client data
 Note over S: Verify challenge, origin, RP and signature
```
UniTrack previously implemented administrator TOTP + recovery codes, salted scrypt, password change/session invalidation and role checks; passkeys are a possible future improvement, not claimed implemented. Recovery codes should be single-use and securely stored, never publish real seeds/codes.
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
## Practical references and project applications
Windows PowerShell read-only commands: klist (current ticket cache metadata; do not publish identities), whoami /groups (local identity and group memberships, not proof of remote access), Get-Date (clock), ssh -V, curl.exe --version. Ubuntu WSL2: klist if Kerberos client installed; date -u, ssh -V, openssl version, curl --version. No install necessary; no command executed on user's device. Existing authorized capture filters kerberos, tls.handshake, ssh, eap, eapol, radius, pap, chap (verify supported dissectors), http only for authorized plaintext traffic. TShark: tshark -r example.pcapng -Y "kerberos || eap" -n. -r reads file, -Y display filter, -n disables name resolution; placeholder capture. TLS and SSH protected payload not visible by default. OAuth/OIDC/SAML generally use HTTPS, not unique ports; application logs and safe redacted test fixtures preferable. Tools: Wireshark, OpenSSH, OpenSSL, MIT Kerberos, Keycloak, FreeRADIUS; no setup or live test.
Original offline Python factor classification example (not authentication implementation):
```python
factors = {"password": "knowledge", "pin": "knowledge",
           "security_key": "possession", "fingerprint": "inherence"}
for selected in [("password", "pin"), ("password", "security_key")]:
    categories = {factors[item] for item in selected}
    print(selected, len(categories), "MFA categories" if len(categories) >= 2 else "single category")
```
Expected password+PIN: 1 category; password+security key: 2 categories (assuming independent verified factors). Actual assurance depends on protocol and enrollment.
UniTrack: scrypt password verifier, TOTP admin MFA, session invalidation, CSRF, server-side role authorization, audit entry/exit events; HTTPS and future OIDC/EAP-TLS/passkeys proposals distinct from verified deployment. ProTrack-MX: Supabase Auth verifies identities; RLS enforces row access; user interface hiding is not server authorization. Verify actual policies before claiming security; no code changes.
```mermaid
flowchart TD
 U[User or QR scanner] --> T[HTTPS transport]
 T --> A[Authentication and MFA]
 A --> Z[Server authorization / RLS]
 Z --> D[Approved data]
 Z --> L[Audit log]
```
## Security review
Threats and defenses: phishing -> origin-bound passkeys, safe recovery; replay -> fresh challenge, expiry, replay checks; weak passwords -> salted memory-hard hashing, rate limits, MFA; token theft -> secure storage, short lifetime, revocation and scoped access; certificate errors -> trust and identity validation; broken access control -> enforce server permissions on each action; sensitive logs -> redact passwords, tickets, bearer tokens, private keys, seeds; legacy protocols -> retire SSL, PAP/CHAP and LEAP where possible. No claim a protocol guarantees absolute security.

## Visual companion
![Authentication visual atlas](Assets/19-Authentication-Protocols-Visual-Atlas.svg)
[Ten original panels](Assets/19-Authentication-Protocols-Visual-Atlas.svg). [Offline learning companion](Assets/19-Authentication-Protocols-Interactive.html): protocol reference, Kerberos sequence, factor category model, OAuth/OIDC/SAML comparison. Download and open locally. Original recreations, not pixel-identical chat exports.
## Guides
- [75 Kerberos and SRP](Tools/75-Kerberos-SRP.md)
- [76 TLS SSH HTTPS PKI](Tools/76-TLS-SSH-HTTPS-PKI.md)
- [77 OAuth OIDC SAML SSO](Tools/77-OAuth-OIDC-SAML-SSO.md)
- [78 MFA FIDO passkeys](Tools/78-MFA-FIDO-Passkeys.md)
- [79 PAP CHAP EAP](Tools/79-PAP-CHAP-EAP.md)
## Official references
- [Kerberos RFC 4120](https://www.rfc-editor.org/rfc/rfc4120), [SRP RFC 5054](https://www.rfc-editor.org/rfc/rfc5054)
- [TLS 1.3 RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [SSL prohibition RFC 7568](https://www.rfc-editor.org/rfc/rfc7568), [TLS deprecation RFC 8996](https://www.rfc-editor.org/rfc/rfc8996), [SSH RFC 4251](https://www.rfc-editor.org/rfc/rfc4251), [PKI RFC 5280](https://www.rfc-editor.org/rfc/rfc5280)
- [OAuth security BCP RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), [PKCE RFC 7636](https://www.rfc-editor.org/rfc/rfc7636), [OIDC Core](https://openid.net/specs/openid-connect-core-1_0.html), [SAML OASIS](https://www.oasis-open.org/standards/#samlv2.0)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [FIDO](https://fidoalliance.org/fido2/), [WebAuthn](https://www.w3.org/TR/webauthn-2/), [TOTP RFC 6238](https://www.rfc-editor.org/rfc/rfc6238)
- [PAP RFC 1334](https://www.rfc-editor.org/rfc/rfc1334), [CHAP RFC 1994](https://www.rfc-editor.org/rfc/rfc1994), [EAP RFC 3748](https://www.rfc-editor.org/rfc/rfc3748), [EAP-TLS RFC 9190](https://www.rfc-editor.org/rfc/rfc9190)
- [MIT Kerberos](https://web.mit.edu/kerberos/), [Keycloak](https://www.keycloak.org/), [FreeRADIUS](https://freeradius.org/), [Wireshark](https://www.wireshark.org/download.html), [OpenSSH](https://www.openssh.com/), [OpenSSL](https://www.openssl.org/)

## Checkpoint
No mandatory questions. Await Mark Complete & Next and Section 20. No installation, live authentication or configuration change.
