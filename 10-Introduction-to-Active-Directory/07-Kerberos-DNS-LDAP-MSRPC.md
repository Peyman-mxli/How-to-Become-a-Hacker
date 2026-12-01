# 07 — Kerberos, DNS, LDAP, MSRPC

Module 10 | Section 7/16 | December 1, 2026 | Three mandatory questions, 60 displayed XP; acceptance pending.

[Module index](README.md) · [Kerberos](Guides/AD-Kerberos-Ticket-Exchange.md) · [DNS](Guides/AD-DNS-Service-Discovery.md) · [LDAP](Guides/AD-LDAP-Bind-and-Security.md) · [RPC](Guides/AD-MSRPC-Interfaces.md) · [Tools](Tools/07-AD-Protocol-Inspection.md) · [Offline explorer](Assets/07-AD-Protocols-Interactive.html)

The four protocols connect identity, service discovery, directory operations and distributed Windows administration. Original study notes from learner-supplied Section 7; technical supplements distinguished from course simplifications.

![Original diagrams](Assets/07-AD-Protocols.svg)

| Protocol | Port | Function |
|---|---|---|
| Kerberos | 88 TCP/UDP | Ticket authentication |
| DNS | 53 TCP/UDP | Name and service discovery |
| LDAP | 389 TCP | Directory access |
| LDAPS | 636 TCP | LDAP over TLS |
| MSRPC | 135 TCP + negotiated endpoints | Remote procedures |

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

## DNS

Domain Name System resolves names and supports AD DC discovery and replication. A/AAAA records map hostnames to IPv4/IPv6; PTR records map addresses to names; SRV records advertise service endpoints with priority, weight, port and target hostname. DC Locator uses service-location records (e.g. _ldap._tcp.dc._msdcs.corp.example) and host resolution; further selection/availability checks apply. Dynamic DNS updates can keep records current; secure updates help protect directory-integrated zones. Wrong or stale records cause discovery/communication problems. DNS port 53 TCP and UDP. Original 512-byte UDP limit is historical without EDNS; EDNS permits larger UDP responses, and truncation can trigger TCP retry. TCP is not only a fallback.

The course shows forward lookup of the domain, reverse lookup of a DC address and forward lookup of a host; example outputs indicate a single DNS address and named DC. A domain apex lookup does not guarantee a complete DC inventory. Use SRV records for service discovery. The supplied public-site example illustrates DNS response then HTTP request. Repository examples use documentation-only addresses/names, not actual HTB target data.

~~~powershell
nslookup corp.example
nslookup 192.0.2.10
nslookup dc01.corp.example
nslookup -type=SRV _ldap._tcp.dc._msdcs.corp.example
Resolve-DnsName -Name '_ldap._tcp.dc._msdcs.corp.example' -Type SRV
~~~

Illustrative expected output (not observed): DNS server 192.0.2.53, domain/host A record 192.0.2.10, PTR dc01.corp.example, SRV target dc01.corp.example port 389. Actual results depend on approved DNS zones and record availability. The names above are reserved examples, not intended live targets. The source suggests separate DNS-focused modules for deeper study.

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

## MSRPC

Microsoft Remote Procedure Call implements client-server interprocess calls; RPC interfaces expose defined operations with authorization checks. TCP 135 is Endpoint Mapper, not all RPC traffic; modern Windows commonly uses dynamic TCP 49152–65535 (configurable). Some RPC interfaces use SMB named pipes on TCP 445. Firewall rules must match role, transport and approved paths.

| Interface | Legitimate purpose | Defensive concern |
|---|---|---|
| lsarpc (LSA) | Security policy and identity-related operations | Restrict sensitive policy access, audit changes |
| netlogon | Domain secure-channel and authentication-related operations | Protect secure channels and DCs, patch |
| samr | Remote account/group management and permitted queries | Review remote SAM policy and authorized callers |
| drsuapi | Directory Replication Service operations between DCs | Restrict replication rights and monitor anomalous replication |

The source mentions BloodHound and SAMR reconnaissance: a relationship graph can help authorized audit, not prove compromise. Remote SAM defaults vary by role/version/policy; test application dependencies before restricting. Microsoft's policy name is Network access: Restrict clients allowed to make remote calls to SAM. The course describes replication as copying NTDS.dit: technically DRS replicates directory objects/attributes, not a raw database file transfer. Abuse of sensitive replication privileges can expose credential material; no replication abuse or credential extraction steps included. Protect DC administration, access control, authentication paths, logs and backups.

## Optional read-only tools

Examples are educational, not mandatory; do not query an unrelated domain or reuse prior lab IP. Local inspection on owned Windows:
~~~powershell
ipconfig /all
klist
Get-DnsClientServerAddress -AddressFamily IPv4
~~~
klist displays cached ticket metadata, not passwords; do not publish live identity/ticket information. On approved domain-connected Windows, the AD module and authorized connectivity are prerequisites for Get-ADRootDSE (directory service metadata). DNS commands above are conceptual, use approved DNS namespace only. WSL2 optional local tool check: command -v dig; no install required. No commands executed. No Nmap scan needed; course mentions port discovery but port alone is not identity proof.

## Professional application

Hypothetical UniTrack/ProTrack-MX: separate name discovery, authentication, directory lookup, service-to-service API calls and resource-level authorization; protect credentials in transit, validate TLS certificates, log authorized actions. No project modification.

## References

Official RFC and Microsoft search results retrieved December 1, 2026:
- [RFC 4120: Kerberos V5](https://www.rfc-editor.org/info/rfc4120/)
- [RFC 4511: LDAP protocol](https://www.rfc-editor.org/info/rfc4511/)
- [RFC 4513: LDAP authentication and security](https://www.rfc-editor.org/info/rfc4513/)
- [RFC 7766: DNS over TCP](https://www.rfc-editor.org/info/rfc7766/)
- [Microsoft DNS network ports and EDNS](https://learn.microsoft.com/en-us/windows-server/networking/dns/network-ports)
- [Microsoft DC SRV record verification](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/verify-srv-dns-records-have-been-created)
- [Microsoft AD firewall requirements](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts)
- [Microsoft RPC endpoint mapper](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/restrict-ad-rpc-traffic-to-specific-port)
- [MS-DRSR replication overview](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-drsr/eac7ee18-3630-449d-aefe-d7108d85b4cc)
- [Microsoft remote SAM policy compatibility example](https://learn.microsoft.com/troubleshoot/windows-server/remote/system-cannot-determine-license-server-member-tsls)

## Questions and Answers

Three mandatory questions answered privately from supplied material, 60 displayed XP; acceptance/earned XP not verified. Independent review: Kerberos uses ticket authentication over TCP/UDP 88; DNS resolves hostnames and advertises services; RFC 4511 defines LDAPv3. Exact copied assessment question list withheld because publication eligibility has not been independently established. No mandatory practical exercise. Next: submit, Mark Complete & Next, supply actual Section 8.
