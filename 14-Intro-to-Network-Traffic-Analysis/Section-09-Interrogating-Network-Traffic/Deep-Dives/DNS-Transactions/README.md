# DNS transaction correlation

[Deep dives](../README.md)

Match query/response transaction ID, client/server IPs and ports, transport, question name and type, and chronological context. IDs alone can collide. A resolver can return cached or forwarded responses, and the response bit does not make it authoritative. Inspect RCODE, answer/authority/additional sections, and TTL. A record maps a named owner to IPv4; AAAA maps to IPv6; CNAME points to a canonical owner. Multiple answers and aliases are common. Interpret only historical capture data; a present-day external lookup is not reproducible forensic evidence. For encrypted DNS the queried name may not be visible; report visibility limits rather than guessing. Use numeric display and a sanitized worksheet.
