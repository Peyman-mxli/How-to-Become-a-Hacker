# LDAP bind and transport security

[Lesson](../07-Kerberos-DNS-LDAP-MSRPC.md)

## LDAP

Lightweight Directory Access Protocol (LDAP) v3 is specified in RFC 4511; authentication/security mechanisms in RFC 4513. It is an open standard, cross-platform, not itself open-source software. AD DS provides a directory service, LDAP is a protocol for accessing it, just as a web server implements HTTP. OpenLDAP is another directory implementation. A Directory System Agent (DSA) is a directory server. AD LDAP typically uses TCP 389, LDAPS (LDAP over TLS) TCP 636; UDP 389 is used for certain DC locator/CLDAP operations rather than a normal LDAP session. Global Catalog LDAP uses 3268, TLS 3269.

LDAP connection -> optional StartTLS or implicit TLS -> Bind -> authorized directory operations (Search, Modify, etc.) -> Unbind/close. The example client -> API gateway -> directory server -> permitted user information is illustrative. Directory credential material is protected; LDAP does not expose account passwords to ordinary users.

| Bind mode | Description | Security consideration |
|---|---|---|
| Anonymous simple | Empty name and password | Anonymous authorization only |
| Unauthenticated simple | Nonempty name, empty password | Does not authenticate the named user; avoid accidental anonymous access |
| Name/password simple | Password-bearing Bind | Require appropriately validated protected transport |
| SASL | Mechanism negotiation, e.g. GSSAPI/Kerberos | Integrity/confidentiality depend on negotiated mechanism/security layer |

Simple bind without confidentiality risks cleartext credential exposure. Not all LDAP messages are cleartext by default in every environment: TLS and SASL signing/sealing can protect traffic. Signing protects integrity, not necessarily confidentiality; sealing protects confidentiality. TLS can be negotiated on 389 with StartTLS or established directly on 636. Validate certificates and enforce applicable signing/channel-binding policy with compatibility testing. Never send actual passwords in unprotected bind examples. No live bind/query.

[RFC 4511](https://www.rfc-editor.org/info/rfc4511/) · [RFC 4513](https://www.rfc-editor.org/info/rfc4513/)
