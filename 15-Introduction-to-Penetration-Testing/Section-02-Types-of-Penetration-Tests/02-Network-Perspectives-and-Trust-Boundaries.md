# Network perspectives and trust boundaries

[Classroom](README.md)

A network perspective is where a tester observes a system relative to its defenses. From an external context, a client sees approved internet-facing services. An internal context assumes a defined foothold such as a test VLAN or dedicated workstation; it examines controls that remain after a perimeter is crossed. The term "internal" does not prove an actor is an employee or trusted at every layer.

## Conceptual architecture
Public client -> public application gateway -> application zone -> data zone. Internal client -> employee segment -> internal services. Each arrow is an intended communication relationship, not an assumed permission.

External scope may include web, DNS and mail services; confirm each service is owned by or explicitly authorized for testing by the client. DNS/CDN/public hosting can be shared. Internal scope may include distinct user, server and administration segments. Each segment is separately governed by routing, firewalls and identity rules. Network location is not authentication.

A test vantage should be explicit: approved source network, in-scope destination, identity, allowed methods and record-handling policy. A test from a restricted internal subnet may not represent an admin subnet. Where a logical access path crosses a third party, stop at the contractual boundary and request authorization.

### Example
Fictional internal role STUDENT is allowed a grade application but not the administration service; external clients may reach only the public login. A test matrix can distinguish expected outcomes from observed outcomes in sanitized synthetic data. If the expected rule is denied, a blank log is not a proven deny without adequate measurement. Record observation points and confidence.

Reference: [NIST SP 800-115, sections 2.4 and 5](https://csrc.nist.gov/pubs/sp/800/115/final).
