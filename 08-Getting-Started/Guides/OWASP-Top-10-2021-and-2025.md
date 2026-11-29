# OWASP Top 10:2021 and 2025

[Lesson](../05-Common-Terms.md) | [2021](https://top10.owasp.org/en/) | [2025](https://top10.owasp.org/2025/) | [2025 introduction](https://top10.owasp.org/2025/0x00_2025-Introduction/). HTB teaches 2021; 2025 is latest released edition checked Nov 29 2026. OWASP Open Worldwide Application Security Project, formerly Open Web Application Security Project. Awareness categories not exhaustive security testing methodology; use WSTG, ASVS, cheat sheets and risk context. Category labels attributed to OWASP; independent original examples.
| 2021 ID | Category | 2025 relationship | Meaning/example | Defense |
| --- | --- | --- | --- | --- |
| A01 | Broken Access Control | A01 | Server permits access outside account authorization; student A reads record B. | Server-side ownership, RBAC, deny by default, test permissions. |
| A02 | Cryptographic Failures | A04 | Plaintext passwords or sensitive traffic without appropriate encryption. | HTTPS, Argon2id/scrypt, secure keys, authenticated encryption as appropriate. |
| A03 | Injection | A05 | Untrusted data alters interpreter instructions; SQL, OS, LDAP injection, XSS. | Parameterized queries, safe APIs, context-specific output encoding, validation. |
| A04 | Insecure Design | A06 | Password reset designed without adequate ownership verification. | Threat modeling, abuse cases, secure requirements/design reviews. |
| A05 | Security Misconfiguration | A02 | Production Flask debugging reveals detailed errors. | Harden settings, disable debug, restrict storage, minimize services. |
| A06 | Vulnerable and Outdated Components | A03 (broader) | Unsupported vulnerable dependencies. | Inventory, security advisories, supported tested updates, SCA. |
| A07 | Identification and Authentication Failures | A07 (renamed) | Stolen session remains valid after password change. | MFA as appropriate, password hashing, session revocation, rate limits and recovery controls. |
| A08 | Software and Data Integrity Failures | A08 (renamed) | Unverified updates or packages from untrusted sources. | Trusted repositories, verify artifacts, signed releases, protected pipelines. |
| A09 | Security Logging and Monitoring Failures | A09 (renamed) | Repeated failed admin logins go unrecorded or unnoticed. | Protected logs, actionable alerts, incident response, test monitoring. |
| A10 | Server-Side Request Forgery | A01 (consolidated) | Backend remote-image fetch crosses unintended trust boundary. | Allow approved destinations, validate resolved addresses and redirects, segment and restrict outbound access. |
| Rank | 2021 | 2025 |
| --- | --- | --- |
| A01 | Broken Access Control | Broken Access Control |
| A02 | Cryptographic Failures | Security Misconfiguration |
| A03 | Injection | Software Supply Chain Failures |
| A04 | Insecure Design | Cryptographic Failures |
| A05 | Security Misconfiguration | Injection |
| A06 | Vulnerable and Outdated Components | Insecure Design |
| A07 | Identification and Authentication Failures | Authentication Failures |
| A08 | Software and Data Integrity Failures | Software or Data Integrity Failures |
| A09 | Security Logging and Monitoring Failures | Security Logging and Alerting Failures |
| A10 | Server-Side Request Forgery | Mishandling of Exceptional Conditions |
A06:2021 broadened into A03:2025 supply chain failures; SSRF consolidated into A01; A10 new exceptional conditions. Authorization failure should deny safely rather than grant without verified policy, with safety-critical availability designed explicitly. Supply chain includes dependencies/build/distribution, not just outdated components. Do not equate category ranks with project-specific severity. Safe SQLite:
```python
cursor.execute(
    "SELECT id FROM students WHERE matricula = ?",
    (matricula,)
)
```
? separates bound value, tuple one parameter; validate and authorize independently; use safe APIs and context-aware output encoding. SSRF approved destinations, validate resolved addresses and redirects, restrict egress. For UniTrack and ProTrack-MX use authorized synthetic accounts and staging, verify permissions/RLS, hashing, dependency provenance, configuration, sessions, logs/alerts and safe errors. If unsure use approved test plan and record observed evidence before calling finding confirmed. No project audit performed. [Offline reference](../Assets/05-Common-Terms-Interactive.html).