# HTTP architecture and request semantics

[Class index](README.md)

HTTP carries request/response semantics independently of the transport. HTTP/1.1 text start-line and header fields end with a blank line; framing may use content length, transfer coding or protocol semantics. HTTP/2 and HTTP/3 use framed/binary representations, not the same text wire layout, yet have similar method semantics. Stateless protocol does not prohibit a server application from maintaining a user session. HTTPS refers to the security scheme; alternate ports are possible.

Example fictional request:

```http
GET /health HTTP/1.1
Host: demo.example
Accept: application/json

```

Method GET asks for existing representation; /health is origin-form target; HTTP/1.1 version; Host identifies origin; Accept describes preferred representation. A response may be `HTTP/1.1 200 OK` plus `Content-Type: application/json`, `Content-Length`, blank line and JSON. Header names are case-insensitive, method tokens case-sensitive. HEAD has no response content even if Content-Length describes hypothetical GET representation.

| Method | Example behavior | Important caveat |
|---|---|---|
| GET | Fetch published page | Read-only semantics; app may be buggy |
| HEAD | Inspect response metadata | No content |
| POST | Submit feedback to resource | May have side effects; not just creation |
| PUT | Replace a named document | Repeating same request intended same effect; may need authorization |
| DELETE | Remove logical association | Not necessarily erase storage |
| TRACE | Diagnostic loopback | Do not send secrets; commonly disabled |
| OPTIONS | Ask supported communication options | Allow may vary per resource; not proof authorization |
| CONNECT | Establish proxy tunnel | Policy-controlled; conventional TLS tunnels |

Safe means intended read-only semantics, not risk-free. Idempotent means repeat intent equivalent to single application; status may differ, logs may change. GET/HEAD required on general-purpose servers, but a resource may respond 404, 401 or 405. Avoid testing state-changing methods on production resources. Distinguish 401 authentication, 403 refusal/authorization, 405 unsupported for target, and 501 method not implemented.

Optional read-only demonstration: use the offline PCAP in Wireshark with display filter `http.request`; identify method and target, compare the response code. The command guide includes a loopback-only optional curl example. No external requests.

References: [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112), [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114).
