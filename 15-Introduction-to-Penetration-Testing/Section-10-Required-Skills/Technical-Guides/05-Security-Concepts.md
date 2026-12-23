# Security principles and vulnerability mechanisms

[Classroom](../README.md)

Confidentiality, integrity and availability guide risk assessment. Authentication, authorization, and accounting answer who, what and what happened. Encryption protects data under appropriate keys and modes; hashing provides a digest and is not reversible encryption. Password storage requires an appropriate salted password-hashing scheme rather than ordinary fast hashes alone.

| Mechanism | Why it matters | Defensive response |
|---|---|---|
| SQL injection | Untrusted input changes query meaning | Parameterized queries, least privilege |
| XSS | Untrusted content is interpreted as browser code | Context-appropriate output encoding, safe DOM APIs, CSP as supplementary defense |
| Buffer overflow | Memory writes exceed intended bounds | Memory-safe implementations, bounds checks, compiler/runtime protections |
| Privilege escalation | Actor gains capabilities beyond intended authority | Least privilege, patching, configuration review |

A crash is not automatically an exploitable overflow; a scanner alert is not automatically a confirmed finding. Test evidence should connect an observed weakness to a security property and bounded impact. Study how controls prevent problems before practicing validation. Never run exploit demonstrations against unapproved systems.
