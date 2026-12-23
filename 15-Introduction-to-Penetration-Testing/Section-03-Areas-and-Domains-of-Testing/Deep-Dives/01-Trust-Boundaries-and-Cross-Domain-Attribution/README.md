# Cross-domain trust boundary attribution

[Deep dives](../README.md)

A domain is a responsibility lens, not a unique attack path. Browser, mobile client, backend, cloud and physical facilities all have different owners and security controls. One server-side authorization failure can affect two clients; avoid counting root causes twice. Record primary control owner and affected contexts. A data storage concern may have both application access policy and resource IAM components; separate independent root causes only when evidence supports them.

Evidence categories: architectural intent, sanitized configuration, runtime observation, and inference. Each depends on version and context. Example: mobile client cannot read a mock object according to one test, yet browser can; verify role/session and same backend. Do not assume the client is the cause. A dependency crossing scope requires separate authorization. An authorized plan can explicitly reserve related domains as pending.
