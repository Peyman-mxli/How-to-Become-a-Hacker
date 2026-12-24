# Section 12/21 — Web Application Testing

[Module index](README.md) | [Expanded classroom](Section-12-Web-Application-Testing/README.md)

## Learning goals

Explain web architecture, request/response flow, the trust boundary between browser, backend and database, injection mechanisms, authentication/authorization/session distinctions, contextual XSS defenses and the role of proxies and local tooling. Understand how to deliver useful, safe testing and remediation under written authorization.

| Topic | Key distinction |
|---|---|
| Three tiers | Presentation, business logic, data layer; logical, not necessarily three servers |
| HTTPS | Protects transport, not business logic |
| SQL injection | Query structure/value separation via driver binding; validation alone insufficient |
| Command injection | Prefer library APIs; avoid untrusted shell syntax and arguments |
| Authentication | Identity verification, not permission to every action/object |
| Sessions | Sensitive token lifecycle and cookie attributes |
| XSS | Prevent untrusted data interpretation through contextual safe rendering |
| Tools | Inspect authorized exchanges; do not equate tool output with findings |
| Reporting | Observations, impact, remediation, limitations and scoped verification |

The supplied lesson names Burp Suite Professional and ZAP. For this portfolio use free Community/manual tooling, ZAP or browser Developer Tools. The interception demonstration is conceptual only, no mandatory live proxy exercise. Python is useful for reproducible local regression checks; scripts require authorization for any target interaction. Never handle real client data or alter project production systems for examples.

## Assessment status

No question or mandatory practice task appears in supplied Section 12. Section XP and platform completion are unverified. Supplemental scripts act entirely offline on fictional data; no learner execution or project testing implied.

## Free references

- [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) and [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) for protocol and testing objectives.
- OWASP Cheat Sheet Series: [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [OS command injection defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html), [authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html).
- [Burp Suite Community/Professional official introduction](https://portswigger.net/burp/documentation/desktop/getting-started), [ZAP getting started](https://www.zaproxy.org/getting-started/), [PortSwigger Web Security Academy](https://portswigger.net/web-security). Use free Community/manual tooling and approved free laboratory environments only; paid features are not required.

Pages reviewed December 23, 2026. Use installed-version documentation for real exercises. The material is an original defensive classroom, not live exploitation instructions or restricted HTB solutions.
