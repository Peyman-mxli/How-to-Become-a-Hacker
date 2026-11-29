# TLS, SSH, HTTPS and PKI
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
## Official references
- [Kerberos RFC 4120](https://www.rfc-editor.org/rfc/rfc4120), [SRP RFC 5054](https://www.rfc-editor.org/rfc/rfc5054)
- [TLS 1.3 RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [SSL prohibition RFC 7568](https://www.rfc-editor.org/rfc/rfc7568), [TLS deprecation RFC 8996](https://www.rfc-editor.org/rfc/rfc8996), [SSH RFC 4251](https://www.rfc-editor.org/rfc/rfc4251), [PKI RFC 5280](https://www.rfc-editor.org/rfc/rfc5280)
- [OAuth security BCP RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), [PKCE RFC 7636](https://www.rfc-editor.org/rfc/rfc7636), [OIDC Core](https://openid.net/specs/openid-connect-core-1_0.html), [SAML OASIS](https://www.oasis-open.org/standards/#samlv2.0)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [FIDO](https://fidoalliance.org/fido2/), [WebAuthn](https://www.w3.org/TR/webauthn-2/), [TOTP RFC 6238](https://www.rfc-editor.org/rfc/rfc6238)
- [PAP RFC 1334](https://www.rfc-editor.org/rfc/rfc1334), [CHAP RFC 1994](https://www.rfc-editor.org/rfc/rfc1994), [EAP RFC 3748](https://www.rfc-editor.org/rfc/rfc3748), [EAP-TLS RFC 9190](https://www.rfc-editor.org/rfc/rfc9190)
- [MIT Kerberos](https://web.mit.edu/kerberos/), [Keycloak](https://www.keycloak.org/), [FreeRADIUS](https://freeradius.org/), [Wireshark](https://www.wireshark.org/download.html), [OpenSSH](https://www.openssh.com/), [OpenSSL](https://www.openssl.org/)
