# Section 12 expanded classroom — Web Application Testing

[Lesson](../12-Web-Application-Testing.md) | [Module](../README.md)

![Nine web security panels](Visuals/web-security-map.svg)

## Technical guides

- [Three-tier web architecture and trust boundaries](Technical-Guides/01-Three-Tier-Architecture.md)
- [HTTP, HTTPS and browser inspection](Technical-Guides/02-HTTP-and-Browser-DevTools.md)
- [Database injection mechanisms and prevention](Technical-Guides/03-SQL-and-NoSQL-Injection-Defense.md)
- [OS command injection prevention](Technical-Guides/04-Command-Injection-Defense.md)
- [Authentication and object authorization](Technical-Guides/05-Authentication-and-Authorization.md)
- [Session management and cookie properties](Technical-Guides/06-Session-Management.md)
- [Cross-site scripting and contextual output handling](Technical-Guides/07-XSS-and-Output-Handling.md)
- [Proxy tools, DevTools and free resources](Technical-Guides/08-Proxy-and-Free-Tooling.md)
- [Ethical web testing and actionable reporting](Technical-Guides/09-Ethics-Reporting-and-Remediation.md)

## Optional practical resources

- [Offline three-view classroom](Visuals/classroom.html): fictional HTTP exchanges, role-policy reasoning, safe plain-text rendering.
- [Command reference](Command-Reference.md), [regression evidence worksheet](Evidence-Worksheet.md).
- [Worked examples](Extra-Examples/README.md) and [deep dives](Deep-Dives/README.md).
- [Original practice exam](Review-and-Exam/Practice-Exam.md) and [explained solutions](Review-and-Exam/Explained-Solutions.md).
- [Offline Python defensive regression demonstration](Tools/check_web_controls.py) and [fictional JSON case data](Tools/mock-web-cases.json).

Study architecture and protocols, read vulnerability/control guides, inspect examples and use the offline classroom. Run the optional standard-library script using the command reference if Python is already installed. Record actual observations with sanitized evidence, not assumptions. The demonstration creates an in-memory SQLite database, handles text and evaluates a fictional authorization policy, with no target network interaction. No new software required.

## Free references

- [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) and [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) for protocol and testing objectives.
- OWASP Cheat Sheet Series: [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [OS command injection defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html), [authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html).
- [Burp Suite Community/Professional official introduction](https://portswigger.net/burp/documentation/desktop/getting-started), [ZAP getting started](https://www.zaproxy.org/getting-started/), [PortSwigger Web Security Academy](https://portswigger.net/web-security). Use free Community/manual tooling and approved free laboratory environments only; paid features are not required.

Pages reviewed December 23, 2026. Use installed-version documentation for real exercises. The material is an original defensive classroom, not live exploitation instructions or restricted HTB solutions.
