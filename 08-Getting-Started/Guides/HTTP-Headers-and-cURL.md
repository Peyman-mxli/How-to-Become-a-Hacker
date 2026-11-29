# HTTP headers and cURL

[Lesson](../08-Web-Enumeration.md)

cURL transfers data over protocols such as HTTP/S. -I HEAD headers, -L follow redirects, -i include headers/body, -v diagnostics, -o file, --max-time total timeout. HEAD may differ from GET; review Location and scope before following redirects. Source curl -IL historical fictional company response HTTP/1.1 200 OK, Date Fri 18 Dec 2020 22:24:05 GMT, Server Apache/2.4.29 (Ubuntu), Link WordPress REST API /index.php/wp-json/ rel api.w.org and shortlink, Content-Type text/html charset UTF-8. Header indicates reported technology, not authoritative version/weakness. 
| Status | Meaning | Interpretation |
| --- | --- | --- |
| 200 | OK | Request succeeded |
| 204 | No Content | Succeeded without body |
| 301 | Moved Permanently | Permanent redirect |
| 302 | Found | Temporary redirect |
| 307 | Temporary Redirect | Preserves request method |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Server refuses request |
| 404 | Not Found | Missing or not disclosed |
| 429 | Too Many Requests | Rate limited |
| 500 | Internal Server Error | Unexpected server condition |
| Security header | Purpose |
| --- | --- |
| Content-Security-Policy | Restrict content sources |
| Strict-Transport-Security | HTTPS for host |
| X-Content-Type-Options | Prevent inappropriate MIME interpretation |
| Referrer-Policy | Control referrer information |
| Permissions-Policy | Control selected browser features |
| Set-Cookie | Secure, HttpOnly, SameSite protections where appropriate |
Missing headers are context-dependent, not automatic findings. Avoid exposing session cookies, tokens or headers in public notes. For current authorized HTB lab ordinary initial GET with headers `curl -i --max-time 20 "$TARGET"` where TARGET is exact assigned URL including port; do not auto-follow external redirects. Check installed curl --version. Windows PowerShell 5.1 curl may be alias; use curl.exe or WSL curl. Official https://curl.se/docs/manpage.html ; https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status ; https://cheatsheetseries.owasp.org/. No requests sent by assistant.


## Learner evidence

Initial GET returned 200, Apache/2.4.41 (Ubuntu), HTML UTF-8 and 990 bytes. Robots response 200, text/plain and 45 bytes. Disclosed login page returned 200, 1666 bytes, PHP session cookie and cache prevention headers. No actual endpoint or cookie value published. Learner retrieved flag via browser; no additional software installed.
