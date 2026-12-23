# Web and API application security

[Classroom](README.md)

Map a request from browser to server, authentication/session middleware, application authorization, data service and response. Authentication confirms identity; authorization determines permitted actions on resources; a session maintains context. APIs share these requirements even when clients render interfaces differently.

| Class | Mechanism | Safe defensive validation |
|---|---|---|
| SQL injection | Untrusted input changes SQL structure | Review prepared statements and bound parameters; use normal dummy input |
| XSS | Untrusted text becomes active browser content | Review context-specific output encoding and sanitization |
| Broken authentication | Identity checks or session issuance/lifecycle fail | Compare documented sign-in and expiration controls with owned test accounts |
| IDOR/BOLA | Resource access not checked for the current actor/action | Seed a role matrix with fictional objects and approved access expectations |
| Sensitive data exposure | Data handled or disclosed outside policy | Inspect storage/transport/logging policies, minimize data |
| Third-party integration | Trust crossing relies on an external service | Check contractual scope and mock dependency boundaries |

Example: fictional student A can read only A's record. A hidden UI button is not server enforcement. A test plan includes allowed and denied cases for both teachers and students. Scope may include the application but not the external payment, email or storage provider. Use a local mock, or seek separate written approval.

Free tools: OWASP WSTG guidance, ZAP for approved isolated tests, browser dev tools and curl for local contexts. No real endpoint or exploit payload is used. [OWASP WSTG](https://wstg.owasp.org/) and [BOLA testing guidance](https://wstg.owasp.org/latest/16-API_Testing/02-Broken_Object_Level_Authorization/) provide methodology. The latter uses a changing latest branch; cite version used in actual reports.
