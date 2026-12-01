# Kerberos ticket exchange

[Lesson](../07-Kerberos-DNS-LDAP-MSRPC.md)

## Kerberos

Kerberos V5 is the default Windows domain-account authentication protocol since Windows 2000 in the source's framing. It is an open standard (RFC 4120). The KDC (Key Distribution Center) runs on a domain controller and provides Authentication Service (AS) and Ticket Granting Service (TGS). Tickets let clients authenticate to services without repeatedly transmitting passwords. Mutual authentication is available when the application exchange requests it. KDCs do not need a session table for every issued ticket, but clients/services maintain keys, tickets and replay protections; authentication events can be logged.

| Exchange | Direction | Meaning |
|---|---|---|
| AS-REQ | Client to KDC | Request initial ticket; typical password-based preauthentication proves possession of a password-derived key with an encrypted timestamp |
| AS-REP | KDC to client | TGT protected by krbtgt key, plus client-readable session-key material protected with client key |
| TGS-REQ | Client to KDC | Request service ticket using TGT and authenticator; identify desired service by SPN |
| TGS-REP | KDC to client | Service ticket protected by service key, with client-readable session-key material |
| AP-REQ | Client to service | Present service ticket and authenticator; server validates |
| AP-REP | Service to client | When requested, mutual authentication response |

The supplied lesson simplifies the service ticket key to an NTLM password hash. This describes RC4-HMAC context, not all Kerberos encryption. AES-based keys can be used; password itself is not transmitted and the entire AS-REQ is not encrypted using the raw password. A valid ticket alone is insufficient without applicable session key and authenticator checks. Authorization still depends on resource policy. Clock synchronization and service identity are important. Port 88 TCP/UDP. Supplemental port 464 TCP/UDP for password-change service. An open port does not establish a machine's DC role.

Source example is a database or intranet application; original diagram uses a fictional database service. No ticket extraction, credential recovery, live scan or exploitation.

[RFC 4120](https://www.rfc-editor.org/info/rfc4120/)
