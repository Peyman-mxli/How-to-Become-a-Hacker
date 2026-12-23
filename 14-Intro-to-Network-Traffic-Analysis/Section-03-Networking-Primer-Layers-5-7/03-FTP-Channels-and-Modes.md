# FTP control and data architecture

[Class index](README.md)

Classic FTP (RFC 959) separates control commands/responses from data transfer. The control connection is normally initiated by a client ephemeral port toward server port 21. For conventional server-initiated active data transfer, the server default data port is 20 and the client listens on a chosen port (presented in PORT, or EPRT for extended addressing). Client requests a transfer (LIST or RETR) over control; data connection is established separately. This can fail when client-side NAT or firewall disallows unsolicited inbound connections.

In passive operation, client sends PASV or EPSV; server listens on a negotiated data port, replies with endpoint information, then client connects outbound to that data endpoint. Example fictional reply `227 Entering Passive Mode (192,0,2,20,195,80)`: numeric port = 195*256+80=50000. EPSV can provide a port without embedding an address; useful with NAT/IPv6. Server must still allow its configured data port range; never open broad firewall rules to solve a theory exercise.

| Aspect | Active | Passive |
|---|---|---|
| Control initiator | Client | Client |
| Data initiator | Server | Client |
| Standard server data port | 20 default, configuration may differ | Negotiated |
| Typical challenge | Client-side inbound flow | Server-side passive range/NAT |

The original standard defaults to server initiation; contemporary curl defaults to passive, so do not confuse implementation behavior with protocol history. FileZilla supports FTP/FTPS/SFTP; native FTP has been removed in major browsers. For authorized secure file transfer prefer an appropriately configured maintained SFTP or FTPS service. SFTP rides SSH, not FTP commands; FTPS protects FTP with TLS and data-channel policies. Do not run live FTP with sensitive credentials.

Offline exercise: inspect TCP flow ports in the fixture. Locate the passive response's numeric endpoint, correlate the following independent TCP stream and its data. Explain why BPF `tcp port 21` misses that data channel. No service is installed or connected.

References: [RFC 959](https://www.rfc-editor.org/rfc/rfc959), [RFC 2428](https://www.rfc-editor.org/rfc/rfc2428), [RFC 4217](https://www.rfc-editor.org/rfc/rfc4217), [curl manual](https://curl.se/docs/manpage.html).
