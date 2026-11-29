# MFA, FIDO and passkeys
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
