# Section 20 — Practical Web Requests and DNS Troubleshooting

December 11, 2026 | [Lesson](../20-Interacting-With-The-Web.md) | [Module index](../README.md)

## Scope and evidence

Optional learner-executed practice on the assigned HTB Windows host and then the learner's own Windows computer. Public example.com and the learner-owned UniTrack landing page were requested with GET. No authentication testing, exploitation, software installation, network configuration changes or production changes were performed in the recorded steps. Evidence is based on learner-supplied terminal output, not assistant-executed commands. Personal identities, private paths, lab DNS addresses, request identifiers and cookie/token values are excluded.

## Remote environment and DNS diagnosis

- `$PSVersionTable.PSVersion`: 5.1.22000.832.
- `Get-Command curl -All`: alias curl points to Invoke-WebRequest; native curl.exe version 7.83.1.0 also present.
- `Invoke-WebRequest -Uri "https://example.com" -Method GET -UseBasicParsing -TimeoutSec 20`: remote name could not be resolved.
- `Resolve-DnsName example.com`: Winsock 10054, connection reset.
- `Get-DnsClientServerAddress -AddressFamily IPv4`: two Ethernet interfaces configured with a private DNS address and loopback respectively; loopback interface had no dedicated server.
- Explicit query to the already configured private DNS resolver: RCODE_SERVER_FAILURE (SERVFAIL, DNS response code 2). Cause of resolver failure remains unconfirmed; this does not prove an intentional internet block.
- A repeated GET on the remote session failed again. Switched to a separate local PowerShell session and checked identity with whoami. No DNS changes or bypass attempts. Local shell version and alias inventory were not separately measured.

## Local HTTP request and object inspection

```powershell
$response = Invoke-WebRequest -Uri "https://example.com" -Method GET -UseBasicParsing -TimeoutSec 20
$response
```

Two local GET requests were entered without visible errors; the second stored response displayed HTTP/1.1 200 OK and RawContentLength 577 bytes. Transfer-Encoding chunked, Connection keep-alive, Allow GET/HEAD, Cloudflare cache HIT, Age 3134 seconds, Accept-Ranges bytes and alternative HTTP/3 service advertisement were observed. The alternative-service header does not establish HTTP/3 use. ParsedHtml and Forms were blank; Links, Images and InputFields were empty in the displayed response. The object was inspected directly rather than using a separate Get-Member call.

## Applied learning: UniTrack

The learner issued the same read-only GET against the public landing page of their own application, replacing the previous response variable. HTTP 200 OK, RawContentLength 47856 bytes, HTML content and parsed links were observed. Header enumeration used `$response.Headers`.

| Header | Observed value or interpretation |
|---|---|
| cf-cache-status | DYNAMIC |
| Content-Security-Policy | frame-ancestors 'none'; base-uri 'self'; object-src 'none'; form-action 'self' |
| Permissions-Policy | camera=(self), microphone=(), geolocation=() |
| Referrer-Policy | no-referrer |
| Strict-Transport-Security | max-age=31536000 |
| X-Content-Type-Options | nosniff |
| X-Frame-Options | DENY |
| Cache-Control | private, no-store, max-age=0 |
| Vary | Cookie,Accept-Encoding |
| Pragma | no-cache |
| Content-Type | text/html; charset=utf-8 |
| Server / X-Render-Origin-Server | cloudflare / gunicorn (reported metadata) |
| Set-Cookie | present; value intentionally omitted; Secure, HttpOnly and SameSite not verified from truncated evidence |

Date, request identifiers, chunked transfer, keep-alive and alternative service headers were also present. Header presence alone does not establish complete security. Observed CSP lacks script-src and default-src; comprehensive XSS mitigation was not assessed. Camera policy is consistent with QR scanning, subject to browser permission. No new UniTrack audit or configuration change was performed.

```powershell
$response.Content | Select-String -Pattern '<title>.*?</title>' | ForEach-Object { $_.Matches.Value }
```

Observed title: UniTrack | Control de acceso QR y credenciales. This extracts the simple single-line title from the stored HTML without another network request. It is not a general HTML parser.

## Download and cleanup

```powershell
Test-Path "$env:TEMP\htb-s20-example.html"
Invoke-WebRequest -Uri "https://example.com" -UseBasicParsing -OutFile "$env:TEMP\htb-s20-example.html"
Get-Item "$env:TEMP\htb-s20-example.html" | Select-Object Name, Length, FullName
Get-FileHash "$env:TEMP\htb-s20-example.html" -Algorithm SHA256
Remove-Item -LiteralPath "$env:TEMP\htb-s20-example.html"
Test-Path -LiteralPath "$env:TEMP\htb-s20-example.html"
```

Initial exact destination check False; subsequent file inventory showed 577 bytes. SHA-256 output: `25DDF2C883E0D1958EA971D279A7E4F0FD446724EE3DB7DB19DADABD4A62E484`. No trusted reference hash was compared, so only digest calculation is verified, not publisher authenticity or content equality. The download and removal commands above were instructed; their exact execution output was not supplied. File existence, size, hash and final absence were directly evidenced. An initial relative-path check returned False but checked the wrong directory; corrected exact-path check returned False, confirming final absence.

## Completion

All ten adapted optional practical milestones evidenced: remote version and alias inspection, successful local GET, response inspection, status, headers, title extraction, downloaded file existence, SHA-256 calculation and final absence. The Python local server and legacy WebClient examples remain unexecuted. No mandatory HTB questions or practical acknowledgment; platform acceptance/XP not established. Next: Mark Complete & Next, then actual Section 21/23.

