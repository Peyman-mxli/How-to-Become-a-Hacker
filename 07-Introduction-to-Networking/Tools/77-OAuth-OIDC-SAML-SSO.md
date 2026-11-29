# OAuth, OIDC, SAML and SSO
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
## Official references
- [Kerberos RFC 4120](https://www.rfc-editor.org/rfc/rfc4120), [SRP RFC 5054](https://www.rfc-editor.org/rfc/rfc5054)
- [TLS 1.3 RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [SSL prohibition RFC 7568](https://www.rfc-editor.org/rfc/rfc7568), [TLS deprecation RFC 8996](https://www.rfc-editor.org/rfc/rfc8996), [SSH RFC 4251](https://www.rfc-editor.org/rfc/rfc4251), [PKI RFC 5280](https://www.rfc-editor.org/rfc/rfc5280)
- [OAuth security BCP RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), [PKCE RFC 7636](https://www.rfc-editor.org/rfc/rfc7636), [OIDC Core](https://openid.net/specs/openid-connect-core-1_0.html), [SAML OASIS](https://www.oasis-open.org/standards/#samlv2.0)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [FIDO](https://fidoalliance.org/fido2/), [WebAuthn](https://www.w3.org/TR/webauthn-2/), [TOTP RFC 6238](https://www.rfc-editor.org/rfc/rfc6238)
- [PAP RFC 1334](https://www.rfc-editor.org/rfc/rfc1334), [CHAP RFC 1994](https://www.rfc-editor.org/rfc/rfc1994), [EAP RFC 3748](https://www.rfc-editor.org/rfc/rfc3748), [EAP-TLS RFC 9190](https://www.rfc-editor.org/rfc/rfc9190)
- [MIT Kerberos](https://web.mit.edu/kerberos/), [Keycloak](https://www.keycloak.org/), [FreeRADIUS](https://freeradius.org/), [Wireshark](https://www.wireshark.org/download.html), [OpenSSH](https://www.openssh.com/), [OpenSSL](https://www.openssl.org/)
