# HTTP debugging and response analysis
Start with authorized endpoint and expected API contract. Verify scheme/host/path, method, query encoding, headers, body and auth. Check DNS/TCP/TLS before diagnosing application status. Use curl -i to inspect response and -v only when needed; redact credentials and cookies. A timeout is not an HTTP status. A redirect can change destination or method; inspect before following. 401 indicates authentication challenge/failure; 403 refusal; 429 rate limiting; 5xx server-side failure. A successful 200 can still contain an application error or wrong data.

## Practice
Start local fixture; compare GET /health, GET /missing, GET /auth with and without dummy token, POST /items with valid and malformed JSON. Expected 200, 404, 401/200, 201/400. Record actual status, headers and body, not screenshots with credentials. No runtime tests performed.

## Review
Why separate transport and HTTP errors? A network failure may never reach server. Why inspect Content-Type? To choose parser. Why avoid blind retries? POST can cause duplicate changes. Why avoid curl -k? It disables TLS peer verification.
