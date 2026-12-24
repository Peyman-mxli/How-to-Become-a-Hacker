# HTTP, HTTPS and browser inspection

[Classroom](../README.md)

HTTP defines request and response semantics. In a synthetic request, the method describes the operation, the target identifies the resource, headers carry metadata, and some requests contain a body. Responses carry status, headers and optional content. HTTPS uses TLS for transport security; a proxy can terminate TLS and forward traffic under its own security configuration.

```http
GET /training/catalog HTTP/1.1
Host: portal.example
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json

{"course":"demo"}
```

This is a text-only fictional exchange, not a target request. GET is defined as safe/read-oriented, but a flawed service could still cause side effects. A status 200 means a response succeeded according to server semantics, not that access policy is correct. 401 indicates missing/invalid authentication for the requested resource (typically with WWW-Authenticate); 403 indicates refusal; 404 may be used to avoid revealing resource existence. Evidence must consider the actual policy and application behavior.

In browser Developer Tools, Network shows request/response metadata; Elements/Inspector shows the document; Console shows messages; Storage/Application shows client state where permitted. Use a dedicated synthetic profile, not personal browsing. Do not capture, disclose or copy real session cookies. See [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP).
