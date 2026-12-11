# PowerShell HTTP Requests and Response Objects

[Section 20](../20-Interacting-With-The-Web.md)

## Request construction

A request comprises a method, destination, headers and optionally a body. GET and HEAD are read-only in intended semantics; the implementation may still log requests. POST, PUT, PATCH and DELETE can change server state. Never send write requests to an unrelated service. HTTPS is HTTP over TLS; the certificate must be trusted and match the hostname. A proxy can introduce additional routing and authentication requirements.

```powershell
$r = Invoke-WebRequest -Uri "https://example.com" -Method Get -UseBasicParsing -TimeoutSec 20
$r | Get-Member
$r | Select-Object StatusCode,StatusDescription,RawContentLength
$r.Headers
$r.Content
```

The assignment stores one response, not a command string. Get-Member lists actual object members. Select-Object yields objects; Format-List formats for humans. Access a header by dictionary key. Content is body; RawContent is a textual rendering of the response. Links and image entries are references and may use relative paths. Inspect $r.Links and $r.Images only if they exist. A parsed HTML element is not a browser-rendered page.

## Status codes and troubleshooting

| Range | Meaning | Example |
|---|---|---|
| 2xx | Success | 200 OK; 204 no body |
| 3xx | Redirection / cache | 301 moved; 304 not modified |
| 4xx | Client/application rejection | 401 authentication needed; 403 refused; 404 missing; 429 rate limit |
| 5xx | Server or gateway failure | 500 error; 502 bad gateway; 503 unavailable |

Cmdlets can throw on non-success status. Catch errors explicitly; inspect actual response if available. PowerShell 7 has additional status handling options not shared by 5.1. DNS failures, TLS errors, connection refusal and timeouts may occur before any HTTP status exists. Check URI, DNS, connectivity, proxy and TLS before application interpretation. Respect rate limits.

```powershell
try {
    $r = Invoke-WebRequest -Uri "https://example.com" -UseBasicParsing -TimeoutSec 20 -ErrorAction Stop
    $r.StatusCode
} catch {
    $_.Exception.Message
}
```

## Sessions and APIs

- Headers carries a dictionary; ContentType describes the request body's media type; Body carries data; InFile reads a body from a file.
- Credential or authorized token mechanism supplies authentication when appropriate. SessionVariable names a session variable (without dollar sign); WebSession accepts the resulting object in later authorized requests.
- MaximumRedirection limits redirects; UserAgent identifies the client; Proxy and ProxyCredential configure an approved proxy. Never expose tokens, cookies or private responses in public logs.
- Invoke-RestMethod commonly returns parsed data for APIs. WebClient is legacy; prefer modern APIs. Basic parsing is standard in PowerShell 6+; Windows PowerShell 5.1 needs explicit UseBasicParsing for untrusted HTML.

## Defensive review

Status is not proof of authorization or safety. Treat server banners as unverified; do not equate security headers with full application security. Audit network, DNS, proxy and endpoint records together.

## References
- [Windows PowerShell 5.1 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-5.1)
- [PowerShell 7 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-7.5)
- [Invoke-RestMethod](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-restmethod)
- [.NET WebClient deprecation](https://learn.microsoft.com/en-us/dotnet/core/compatibility/networking/6.0/webrequest-deprecated)
- [Python HTTP server](https://docs.python.org/3/library/http.server.html)
