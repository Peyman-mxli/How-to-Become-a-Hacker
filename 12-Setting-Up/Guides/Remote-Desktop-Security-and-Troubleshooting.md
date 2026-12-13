# Remote desktop security and troubleshooting

## Connection layers
1. Network: route/VPN/firewall and destination.
2. Transport: TCP listener, optional negotiated UDP.
3. Identity: trusted certificate or verified fingerprint.
4. Authentication: account, domain, NLA and credential policy.
5. Authorization: permitted remote logon and least privilege.
6. Session: desktop, display, clipboard and device redirection.

## Hardening
Keep clients and servers patched; restrict RDP through approved private access or gateway. Use strong authentication and MFA at the applicable gateway/identity layer. Avoid blanket firewall rules or disabling NLA to fix older clients. Limit file/clipboard/device sharing and apply idle/session policies. Review logs in context rather than interpreting every event as an intrusion. RustDesk self-hosting needs secure relay/rendezvous configuration, key protection, updates and access policy; permanent passwords must be managed as secrets. Obtain explicit consent for recording and support access.

## Diagnostic matrix
| Symptom | Check | Safe response |
|---|---|---|
| Timeout | VPN, route, firewall | Confirm assigned endpoint and authorized path |
| Refused | Listener and port | Inspect service on owned host |
| Certificate mismatch | Server identity | Stop and verify fingerprint |
| Login denied | Account/domain/rights | Verify legitimate credentials, avoid repeated attempts |
| Legacy negotiation failure | NLA/TLS support | Use maintained client, retain secure settings |
| Blank screen | Session/graphics/WSLg | Check logs and supported graphics settings |
| RustDesk unavailable | Endpoint status, relay, permission | Verify peer and approved configuration |

For incident review, preserve relevant timestamped Windows Security and TerminalServices logs, redact secrets, and correlate source address, account and session identifiers. A disconnect is not necessarily a logoff. No changes or tests performed.
