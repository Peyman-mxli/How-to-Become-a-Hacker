# HTTP fundamentals
HTTP is an application protocol. HTTPS adds TLS. URL includes scheme, authority, path and query; fragments are client-side. Headers convey metadata, body carries data. HTTP/2 and HTTP/3 encode messages differently from textual HTTP/1.1 examples.
```http
GET /health HTTP/1.1
Host: 127.0.0.1:8766
Accept: application/json
```
Illustrative response: HTTP/1.1 200 OK, Content-Type: application/json, body {"status":"ok"}. Host identifies authority; Accept requests JSON; Content-Type describes returned body. GET/HEAD are safe by semantics; POST often creates or processes data; PUT replaces, PATCH modifies, DELETE removes, OPTIONS describes options. Status 201 creation, 204 no content, 400 bad input, 401 missing/invalid authentication, 403 refusal, 404 missing or intentionally concealed resource, 429 rate limit, 500 server error. Actual contract matters.
Exercise: identify method, path, headers, body and status for each fixture request. Review: TLS does not prove business authorization; JSON is a format, not encryption. Reference https://www.rfc-editor.org/rfc/rfc9110.html
