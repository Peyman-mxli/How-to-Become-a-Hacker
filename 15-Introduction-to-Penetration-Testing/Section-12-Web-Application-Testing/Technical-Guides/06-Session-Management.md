# Session management and cookie properties

[Classroom](../README.md)

A session connects successive requests to an authenticated context. A session identifier is sensitive, whether stored as an opaque server-side token or a signed application token. Secure randomness, expiration, renewal after authentication/privilege change, revocation and logout behavior matter. Do not paste actual session tokens into reports.

| Cookie attribute | What it helps protect | What it does not guarantee |
|---|---|---|
| Secure | Transport over HTTPS | Application authorization |
| HttpOnly | Restricts typical JavaScript cookie access | Prevention of all XSS effects |
| SameSite | Restricts some cross-site cookie sending, depending on value/context | Complete CSRF or all cross-origin protections |

Set appropriate lifetime, scope (Domain/Path), and attributes per application; distinguish session expiry from browser cookie deletion. A signed token is not automatically encrypted. Cookie attributes are not new authentication factors. Session revocation and CSRF defenses require a design appropriate to the application. Use synthetic/redacted header examples and inspect only authorized records. See [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).
