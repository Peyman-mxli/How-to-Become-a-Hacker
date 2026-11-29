# Robots.txt and client-side source

[Lesson](../08-Web-Enumeration.md)

robots.txt instructs crawlers, not access controls. Source example:
```text
User-agent: *
Disallow: /private
Disallow: /uploaded_files
```
User-agent * matching crawlers; Disallow path guidance. Source historical /private leads to HTB admin login; HTML developer comment disclosed test credentials, not reproduced. No credential guessing or authentication attempted in current exercise. Browser Ctrl+U original HTML; F12 or Ctrl+Shift+I inspector live DOM; Ctrl+Shift+K Firefox console. JS can alter DOM. Browser receives HTML/CSS/JS/public assets; backend must retain private keys, database passwords, protected records and server-only logic. Original harmless comment:
```html
<!-- TODO: remove development placeholder before production -->
```
Do not store secrets in client code, comments or public assets; server-side authorization and secure secret management required. RFC 9309 https://www.rfc-editor.org/rfc/rfc9309.html ; Firefox docs https://firefox-source-docs.mozilla.org/devtools-user/. For UniTrack and ProTrack-MX ensure protected endpoints and RLS/authorization, no secret in frontend bundles. No actual target accessed by assistant.
