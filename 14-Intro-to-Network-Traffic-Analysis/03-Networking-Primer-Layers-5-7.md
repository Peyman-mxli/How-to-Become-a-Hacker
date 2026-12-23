# Section 03 — Networking Primer: Layers 5–7

[Module index](README.md) | [Expanded classroom](Section-03-Networking-Primer-Layers-5-7/README.md) | [Section 02](02-Networking-Primer-Layers-1-4.md)

## Learning objectives

Recognize HTTP requests and responses; distinguish HTTP semantics from HTTPS transport security; explain traditional and passive FTP data connections; classify SMB communication and investigate repeated authentication failures without assuming malicious intent. All original exercises are offline or explicitly local-only, with artificial data. No mandatory graded practical appears.

## Upper-layer responsibilities

OSI Application, Presentation and Session describe application protocol functions, data representation/security and conversation management. The four-layer TCP/IP model groups them into Application; actual implementations do not map every TLS or authentication operation to exactly one OSI layer. TCP connection state and application session state are distinct.

## HTTP

HTTP is a stateless request/response application protocol. Each request carries its own semantics; servers may maintain application state with cookies, sessions or tokens. HTTP began around 1990; modern HTTP/1.1 and HTTP/2 usually operate over TCP, while HTTP/3 carries HTTP over secure QUIC/UDP. HTTP/1.1 without TLS is observable as cleartext where the capture point can see it. The default http URI port is 80/TCP, and 8000 or 8080 are configurable alternatives, not additional default HTTP ports. A TCP handshake does not prove an HTTP application session or successful request.

| Method | Meaning | Safety/idempotency |
|---|---|---|
| GET | Retrieve a representation | Safe, idempotent |
| HEAD | Retrieve metadata as for GET without response content | Safe, idempotent |
| POST | Process supplied content under resource-specific semantics | Generally neither |
| PUT | Create/replace representation at known target URI | Idempotent, not safe |
| DELETE | Remove target resource association | Idempotent, not safe |
| TRACE | Request loopback diagnostic along path | Safe by definition; often disabled |
| OPTIONS | Describe communication options | Safe, idempotent |
| CONNECT | Establish a tunnel to a target | Not generally safe/idempotent |

General-purpose servers must support GET and HEAD; a particular resource may still reject requests or require authentication. Other methods are optional. POST can do more than create child resources; PUT is a representation-replacement request, not necessarily an in-place file update. DELETE does not guarantee physical erasure. TRACE can expose sensitive request headers if poorly implemented; never test or echo other users' secrets.

Consider a fictional request `GET /health HTTP/1.1` with `Host: demo.example` and a response `HTTP/1.1 200 OK`. The request method, target, HTTP version, headers, optional content and response status are visible in unencrypted traffic. A response 2xx suggests protocol success, 3xx redirection, 4xx client-related conditions, and 5xx server-related conditions. Check exact response and application context rather than assuming method success. RFC 9110 and companion version-specific standards supersede the older RFC 2616 reference.

## HTTPS and TLS

HTTPS uses HTTP protected by TLS. Default port 443; 8443 is a configurable alternate. SSL is obsolete. TLS provides confidentiality, integrity and peer authentication when certificates/keys and validation are correct; it does not itself implement application authorization or protect metadata such as endpoint addresses, packet sizes and timing. Ordinary HTTPS over TCP begins with TCP setup, then TLS handshake. ClientHello typically offers supported versions, cipher suites, key shares, extensions and ALPN; ServerHello selects parameters/key share. TLS 1.3 encrypts later handshake messages (EncryptedExtensions, usually Certificate, CertificateVerify and Finished); client verifies server certificate and handshake, sends Finished, then exchanges protected application data. Resumption/PSK and optional client authentication vary. Older TLS 1.2 used a different key schedule involving a 48-byte master secret; TLS 1.3 uses HKDF-derived handshake/application traffic secrets, not that legacy sequence. Compression is not negotiated for TLS 1.3. The earlier RFC 2246 (TLS 1.0) is obsolete; use RFC 8446 and deployment guidance.

When analyzing a TCP HTTPS PCAP without authorized session keys, HTTP payload normally appears inside protected TLS records. Initial ClientHello/ServerHello and TCP ACKs remain separately visible; TLS alerts and handshake messages may exist. TLS 1.3 outer record type 23 can also wrap encrypted handshake or alert content, so not every record labeled Application Data is an HTTP request. HTTP/3 over QUIC uses TLS 1.3 cryptography but not TLS-over-TCP record framing. Never infer full plaintext visibility or total anonymity from port 443.

## FTP

FTP transfers files using separate control and data TCP connections. Classic unprotected FTP may expose credentials and file content to an authorized capture; never store real credentials or inspect traffic beyond scope. FTP browsers have largely removed native support; use a maintained authorized client where needed. FTPS adds TLS to FTP; SFTP is a distinct SSH file transfer protocol, typically over TCP 22.

| Connection | Traditional port | Direction in classic mode |
|---|---|---|
| Control | TCP 21 | Client initiates |
| Active data | Server source TCP 20 by default | Server connects back to client-provided data endpoint |
| Passive data | Negotiated server port (often high) | Client initiates to server's data endpoint |

In classic active behavior, the client provides an endpoint using PORT (or EPRT); the server initiates the data connection when requested. In passive mode, PASV (or EPSV) requests a server listening port and the client connects to that port. This usually helps with client-side NAT/firewalls but server-side data ranges still must be configured and permitted. Modern clients often default to passive even though RFC 959 specifies traditional server-initiated default data behavior. Port 20 is not the universal port for every transfer. Login may be authenticated or anonymous if explicitly permitted.

| Command | Purpose |
|---|---|
| USER | Identify account |
| PASS | Provide credential (plaintext in unprotected control) |
| PORT | Specify client's active data endpoint |
| PASV | Request server passive endpoint |
| LIST | Request directory listing via data channel |
| CWD | Change working directory |
| PWD | Report working directory |
| SIZE | Query transfer size per RFC 3659 |
| RETR | Retrieve selected file via data channel |
| QUIT | End control session |

FTP replies include 220 greeting, 331 need password, 230 logged in, 227 passive endpoint, 150 transfer starting, 226 transfer complete, 530 not logged in. These are examples, not a mandatory exact conversation. Correlate control and data flows by port/time and state. Network analyst should not classify all high-port traffic as unrelated.

## SMB

Server Message Block enables shared files, printers, named pipes and other Windows/Samba services. Modern directly hosted SMB commonly uses TCP 445; a legacy NetBIOS session can use TCP 139, with name-service UDP/TCP 137 and datagram UDP 138. NetBIOS UDP traffic is not the typical transport for SMB file operations. Modern supported Windows editions can also use SMB over QUIC (normally UDP 443 with TLS 1.3) where configured. SMB authentication and access controls depend on server/client policy; signing helps integrity and SMB encryption protects payload. A connection at 445 does not establish authenticated access.

A normal trace may show TCP handshake, SMB dialect negotiation, Session Setup authentication, Tree Connect to share, Create/Open, Read/Write, Close and Logoff. Decode visible status, e.g. STATUS_LOGON_FAILURE (0xC000006D), but avoid exposing credential material. Repeated failures or unexpected host-to-host share access are investigation signals, not proof of credential abuse. Correlate event 4625 where enabled, source/target/account role, successful logons, time, asset inventory and approved changes; misconfigured services can cause bursts. Never attempt password guessing, unauthorized share browsing or access as another user.

## Practical analysis

![Eight original visual panels](Section-03-Networking-Primer-Layers-5-7/application-atlas.svg)

[Interactive classroom](Section-03-Networking-Primer-Layers-5-7/interactive.html) covers method semantics, FTP direction and TLS visibility. [Optional lab](Section-03-Networking-Primer-Layers-5-7/08-Offline-Application-Lab.md) creates a deterministic synthetic HTTP/FTP PCAP, a separate genuine in-memory TLS 1.3 byte exchange wrapped as synthetic TCP, and fictional SMB event data. No actual network capture, live service or account is required; no real secrets. Use [command reference](Section-03-Networking-Primer-Layers-5-7/Command-Reference.md).

For UniTrack and ProTrack-MX, enforce authenticated authorization at API endpoints, use HTTPS with verified certificates, log sanitized method/status/timing and restrict file services. Do not expose student records or actual session cookies; no production setting is asserted or modified.

## References

- [RFC 9110 HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9112 HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112), [RFC 9114 HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).
- [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446), [RFC 5246 TLS 1.2](https://www.rfc-editor.org/rfc/rfc5246), [RFC 8996 deprecating TLS 1.0/1.1](https://www.rfc-editor.org/rfc/rfc8996).
- [RFC 959 FTP](https://www.rfc-editor.org/rfc/rfc959), [RFC 2428 EPRT/EPSV](https://www.rfc-editor.org/rfc/rfc2428), [RFC 3659 extensions](https://www.rfc-editor.org/rfc/rfc3659), [RFC 4217 FTP over TLS](https://www.rfc-editor.org/rfc/rfc4217), [curl manual](https://curl.se/docs/manpage.html).
- [IANA service registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml), [Microsoft direct SMB hosting](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/direct-hosting-of-smb-over-tcpip), [SMB over QUIC](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-over-quic), [Windows event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625).
- Source: complete supplied Section 3 on December 22, 2026; independent explanatory content, not copied source screenshots.

## Questions and Answers

Eight mandatory conceptual questions (+40 available XP each) cover original FTP default behavior/port convention, direct SMB transport and port, standard HTTP service/method, HTTPS and protected application payload. Technical concepts cross-checked against standards and matching independent course-specific discussion; distinguish traditional default versus client behavior, answer port ordering and course shorthand versus literal TLS record visibility. Exact HTB submissions are retained privately, not a published answer key. No graded practical; question XP 320 and section XP 20 are available, earned XP/platform acceptance pending.
