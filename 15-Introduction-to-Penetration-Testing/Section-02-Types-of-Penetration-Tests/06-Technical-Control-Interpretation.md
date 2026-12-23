# Technical control interpretation

[Classroom](README.md)

The case mentions different control layers. Each requires different evidence and remediation. TLS is a transport security protocol, SQL input handling is application logic, firewall and segmentation are network policy, patching is software lifecycle, and wireless access combines identity, encryption and boundary design.

## TLS
A server's certificate associates its public key with identity under relevant trust rules. Clients verify validity at the relevant time, certificate chain and hostname; transport protocol/cipher configuration is a separate dimension. Renewed certificates must be deployed and reloaded correctly. Do not disable validation to resolve a warning. Distinguish trust error, expiration and obsolete protocol; none by itself proves a breach.

## Database input handling
An SQL query has syntax and data values. Prepared statements with bound values preserve this separation. For an approved review, inspect how input reaches the query API, verify parameter binding and least-privilege design, then check intended behavior on fictional records. Do not test a bank, production or third-party database. Use regression tests for normal input including names with apostrophes, rather than exploit payloads.

## Firewalls, identity and updates
A firewall rule expresses conditions and an action; broad rules may be justified for some systems but should be documented and evaluated against allowed flows. Segmentation combines controlled flows with workload authorization. A password policy can be checked with sanitized config and test accounts; do not collect passwords. Patch status requires actual build and vendor advisory, including backports, not a scanner banner alone.

## Wireless
Wireless authentication protects access; encryption protects data over a link; guest isolation controls what guest devices can reach. These are distinct. Review approved inventory and configurations, not nearby networks. Even an authenticated wireless user must satisfy application authorization and segmentation. No live wireless testing is required.

Useful references: [OWASP TLS](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html), [OWASP SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet).
