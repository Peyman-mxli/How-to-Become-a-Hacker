# Kerberos and SRP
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
## Official references
- [Kerberos RFC 4120](https://www.rfc-editor.org/rfc/rfc4120), [SRP RFC 5054](https://www.rfc-editor.org/rfc/rfc5054)
- [TLS 1.3 RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [SSL prohibition RFC 7568](https://www.rfc-editor.org/rfc/rfc7568), [TLS deprecation RFC 8996](https://www.rfc-editor.org/rfc/rfc8996), [SSH RFC 4251](https://www.rfc-editor.org/rfc/rfc4251), [PKI RFC 5280](https://www.rfc-editor.org/rfc/rfc5280)
- [OAuth security BCP RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), [PKCE RFC 7636](https://www.rfc-editor.org/rfc/rfc7636), [OIDC Core](https://openid.net/specs/openid-connect-core-1_0.html), [SAML OASIS](https://www.oasis-open.org/standards/#samlv2.0)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [FIDO](https://fidoalliance.org/fido2/), [WebAuthn](https://www.w3.org/TR/webauthn-2/), [TOTP RFC 6238](https://www.rfc-editor.org/rfc/rfc6238)
- [PAP RFC 1334](https://www.rfc-editor.org/rfc/rfc1334), [CHAP RFC 1994](https://www.rfc-editor.org/rfc/rfc1994), [EAP RFC 3748](https://www.rfc-editor.org/rfc/rfc3748), [EAP-TLS RFC 9190](https://www.rfc-editor.org/rfc/rfc9190)
- [MIT Kerberos](https://web.mit.edu/kerberos/), [Keycloak](https://www.keycloak.org/), [FreeRADIUS](https://freeradius.org/), [Wireshark](https://www.wireshark.org/download.html), [OpenSSH](https://www.openssh.com/), [OpenSSL](https://www.openssl.org/)
