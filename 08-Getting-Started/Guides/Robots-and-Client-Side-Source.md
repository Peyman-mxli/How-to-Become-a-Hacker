# Robots.txt and client-side source

[Lesson](../08-Web-Enumeration.md)

robots.txt instructs crawlers, not access controls. Source example:
```text
User-agent: *
Disallow: /private
Disallow: /uploaded_files
```
User-agent * matching crawlers; Disallow path guidance. Source historical /private leads to HTB admin login; HTML developer comment disclosed test credentials, not reproduced. No credential guessing performed; learner later authenticated in the assigned lab using explicitly disclosed test credentials. Browser Ctrl+U original HTML; F12 or Ctrl+Shift+I inspector live DOM; Ctrl+Shift+K Firefox console. JS can alter DOM. Browser receives HTML/CSS/JS/public assets; backend must retain private keys, database passwords, protected records and server-only logic. Original harmless comment:
```html
<!-- TODO: remove development placeholder before production -->
```
Do not store secrets in client code, comments or public assets; server-side authorization and secure secret management required. RFC 9309 https://www.rfc-editor.org/rfc/rfc9309.html ; Firefox docs https://firefox-source-docs.mozilla.org/devtools-user/. For UniTrack and ProTrack-MX ensure protected endpoints and RLS/authorization, no secret in frontend bundles. No actual target accessed by assistant.


## Learner evidence

Learner used existing curl in Ubuntu WSL2. Initial GET with headers and 20-second timeout returned HTTP 200, Apache/2.4.41 (Ubuntu), HTML UTF-8, 990-byte homepage titled HTB Academy, with blog welcome heading and no obvious exposed credential. GET /robots.txt returned HTTP 200, text/plain, 45 bytes, User-agent: * and a disallowed administrative route (exact exercise route omitted). GET of the disclosed route returned HTTP 200, HTML 1666 bytes, PHP session cookie (value omitted), no-store/no-cache headers and POST login form with username/password inputs. HTML comment exposed test credentials (values omitted). Learner authenticated in Chrome using the course-provided laboratory credentials; screenshot showed Logout and an HTB flag. Exact flag, credentials, session identifier, temporary endpoint and screenshot excluded from public notes. No brute-force, additional installation, assistant-run HTTP requests or project modification. All required answer evidence verified; platform acceptance and XP not separately confirmed. Defensive remediation: remove exposed credentials from deployed content, rotate compromised secrets and invalidate affected sessions, enforce server-side authorization, and check build artifacts for secrets. Robots guidance is not authentication.
