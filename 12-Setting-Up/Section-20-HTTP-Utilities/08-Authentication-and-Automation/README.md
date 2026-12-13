# Authentication, automation and API security
Basic encodes credentials, not encryption; use HTTPS for real services. Bearer token grants access according to server policy; API key may identify caller; cookies can hold session state. Authentication identifies, authorization checks permission for each resource/action. Use synthetic token only:
```bash
curl -i -H 'Authorization: Bearer training-only' http://127.0.0.1:8766/auth
curl -i http://127.0.0.1:8766/auth
curl --fail-with-body --max-time 5 -sS http://127.0.0.1:8766/health
```
Expected 200, 401, 200. Do not copy production tokens into command history, traces, CI logs or shared collections. Prefer approved secret store, restricted files or tool-specific secret variables. Environment variables can also leak. For CI check status, JSON schema and expected fields; use bounded timeout, backoff for 429 where allowed, retry only safe/idempotent operations unless contract explicitly supports idempotency keys. For UniTrack use staging/test accounts, CSRF for applicable session-authenticated changes, authorization checks, TLS verification and redacted evidence. No production endpoints tested.
