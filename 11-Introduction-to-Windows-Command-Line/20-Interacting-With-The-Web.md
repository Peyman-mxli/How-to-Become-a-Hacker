# 20 — Interacting With The Web

Module 11 | Section 20/23 | December 11, 2026

[Module index](README.md) · [HTTP guide](Guides/PowerShell-HTTP-Requests-and-Response-Objects.md) · [Transfer guide](Guides/Safe-Web-File-Transfers-and-Integrity.md) · [Commands](Tools/20-Web-Interaction-Commands.md) · [Eight diagrams](Assets/20-Web-Interaction.svg) · [Three offline views](Assets/20-Web-Interaction-Interactive.html)

## Learning goals

Use PowerShell as a web client, inspect HTTP response objects, select useful fields, download approved resources and validate them without running downloaded code. Administrators automate software updates and remote administration; security practitioners use scoped web inspection and approved file transfers. HTTP alone is not remote command execution: an application must explicitly expose such an authorized capability. The supplied lesson also discusses dual-use reconnaissance tools and transfers; this independent portfolio uses harmless text/HTML instead of operational tool staging or data extraction.

## 1. Request and response

A URI identifies a resource; a URL specifies its location. A URL can contain scheme, hostname, optional port, path, query and fragment (the fragment is normally not sent to the server). HTTP typically uses TCP 80; HTTPS normally uses 443 with TLS, which protects transport and authenticates the server when certificates are validated. DNS, routing, proxy, TLS and application status are separate diagnostic layers.

GET retrieves a representation; HEAD requests headers without a body; POST submits data for processing; PUT replaces a resource representation; PATCH requests a partial update; DELETE requests removal; OPTIONS describes communication options; TRACE is diagnostic and often disabled. Actual effects and responses depend on the application. Use GET/HEAD for this read-only example.

## 2. Invoke-WebRequest and help

```powershell
Get-Help Invoke-WebRequest -Full
Get-Help Invoke-WebRequest -Examples
$PSVersionTable.PSVersion
Get-Command curl -All
```

Invoke means call, web identifies the resource context, request means ask the server. Windows PowerShell 5.1 aliases include iwr, curl and wget; modern PowerShell normally retains iwr but not the latter two aliases. curl.exe explicitly selects the native executable when installed. The cmdlet first appeared in Windows PowerShell 3.0. The lesson uses the 5.1 help output; modern PowerShell versions differ in supported protocols, returned types and parsing. Use -UseBasicParsing on Windows PowerShell 5.1 to avoid legacy active HTML parsing; patched systems may warn without it. PowerShell 6+ already uses basic parsing.

```powershell
$r = Invoke-WebRequest -Uri "https://example.com" -Method GET -UseBasicParsing -TimeoutSec 20
$r | Get-Member
$r | Select-Object StatusCode,StatusDescription,RawContentLength
```

Uri selects the destination, Method selects HTTP method, UseBasicParsing chooses safe basic parsing, TimeoutSec bounds the request according to the version. The variable retains the response so additional inspection does not repeatedly request the server. Get-Member reveals the type, methods and properties; Select-Object projects selected properties.

## 3. Response object anatomy

The source's historical example returned HtmlWebResponseObject with legacy DOM properties. Basic parsing typically returns BasicHtmlWebResponseObject; inspect actual members rather than assuming all are available.

| Member | Meaning |
|---|---|
| StatusCode / StatusDescription | HTTP numeric status and reason text (reason may be absent) |
| Headers | Response metadata dictionary |
| Content | Decoded response body |
| RawContent | Rendered status, headers and body, not guaranteed original wire bytes |
| RawContentLength / RawContentStream | Body size and stream representation |
| Links / Images / InputFields | Parsed HTML collections where available |
| Forms / AllElements / ParsedHtml / Scripts | Legacy full HTML parser members; version dependent |
| BaseResponse | Underlying response object; type differs between versions |
| Dispose / Equals / GetHashCode / GetType / ToString | Object methods; availability varies |

```powershell
$r | Format-List Images
$r.Links | Select-Object href,innerText
$r | Format-List RawContent
$r.Headers["Content-Type"]
```

fl is Format-List, a display formatter, not a data transformation. HTML image src may be relative to the page URL. Image metadata does not download image bytes. Basic parsing may expose only a limited set of HTML members; no full browser rendering or JavaScript execution is needed. Use Content when only body data is needed.

## 4. HTTP metadata

The supplied 2022 example illustrates status 200, Content-Type text/html, length, Date, Last-Modified, ETag, Accept-Ranges, Server, HSTS, X-Content-Type-Options, X-Frame-Options and the older X-XSS-Protection header. HSTS instructs supported clients to prefer HTTPS, nosniff discourages MIME guessing, framing policy limits embedding, and X-XSS-Protection is legacy rather than a modern security guarantee. ETag and Last-Modified support cache validation. Server banners are claims, not proof of software versions. Content-Length may be omitted or differ from decoded representation. HTML title, headings, paragraphs and img attributes are content, not headers.

## 5. Downloads and validation

```powershell
$dest = Join-Path $env:TEMP "htb-s20-example.html"
# Check for an existing file first; do not overwrite it.
Test-Path -LiteralPath $dest
# Only proceed if False.
Invoke-WebRequest -Uri "https://example.com" -UseBasicParsing -OutFile $dest
Get-Item -LiteralPath $dest | Select-Object Name,Length
Get-FileHash -LiteralPath $dest -Algorithm SHA256
```

OutFile is a destination path, not a URL; it writes the response body. Use a known harmless source and a dedicated destination; never assume a script is safe because its download succeeded. A hash proves equality against a trusted reference, not safety on its own. Avoid automatically executing remote content. A successful file listing establishes existence, not provenance or correct content.

The source uses PowerView and BloodHound as historical examples of downloadable dual-use tools. Their URLs, versions and operational staging are not required for this lesson. The same syntax is learned with a harmless public HTML file. For a local-only demonstration, use a dedicated directory containing a benign fixture and a Python static server bound to loopback. See the transfer guide.

## 6. Legacy .NET WebClient

The lesson introduces the DownloadFile method on a Net.WebClient object. Its first argument is the source URI; the second is the destination filename. A relative destination depends on process working-directory behavior; use a full path. DownloadFile is synchronous. WebClient is obsolete for new .NET development; prefer HttpClient in application code or PowerShell web cmdlets in scripts. Do not use alternative download APIs to bypass organizational controls.

## 7. Additional learning

Invoke-RestMethod is often convenient for JSON/XML APIs because it deserializes responses. Invoke-WebRequest is helpful for status, headers and raw HTML. SessionVariable creates a named session object and WebSession reuses it for authorized cookies; neither bypasses authentication. Keep credentials out of command history and logs; use approved authentication and never disable TLS validation. Read-only commands can still create server, proxy, DNS, endpoint and network telemetry. Internal transfers are not invisible.

## HTB questions and practice

The supplied section ends with Mark Complete & Next. No mandatory questions or required practical appear. Optional exercise: inspect the PowerShell version and aliases, request example.com, inspect the response, download benign content, validate size/hash and clean up only the dedicated fixture. The optional practical was subsequently completed across ten adapted milestones; see [verified practical report](Guides/Section-20-Practical-Web-Requests-and-DNS-Troubleshooting.md). A digest was calculated but no trusted reference hash compared; final absence verified. Platform completion is pending. Next actual section: 21/23 (source indicates automation; exact title awaits learner material).

## References
- [Windows PowerShell 5.1 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-5.1)
- [PowerShell 7 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-7.5)
- [Invoke-RestMethod](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-restmethod)
- [.NET WebClient deprecation](https://learn.microsoft.com/en-us/dotnet/core/compatibility/networking/6.0/webrequest-deprecated)
- [Python HTTP server](https://docs.python.org/3/library/http.server.html)

**Module 11 Section 20 practical follow-up — December 11, 2026:** Optional ten-milestone web exercise completed with learner evidence. HTB Windows PowerShell 5.1.22000.832, curl alias and curl.exe 7.83.1.0 verified; external GET failed at DNS, default lookup 10054 and configured resolver SERVFAIL; no DNS or firewall changes, cause unconfirmed. Local identity checked, GET example.com and learner-owned UniTrack returned 200 with 577 and 47856 bytes respectively. Response, headers and UniTrack title extraction verified; cookies/identifiers excluded. Security headers present, cookie flags and comprehensive XSS protection unverified. Initial target absence, downloaded 577-byte file, SHA-256 digest and final exact-path absence verified; exact download/removal execution output not supplied, no trusted hash comparison. Relative-path mistake corrected. No Python server, WebClient, installations or application configuration changes evidenced. One new practical guide exact readback verified; Module 11 now 64 guides/references, 160 visual panels, 61 offline views; 20/23 documented (86.96%). Portfolio 189 studied sections, 185 full notes plus two assessment records; 42 responses supplied, 1260 available question XP unchanged, nine modules/146 platform sections previously confirmed. No mandatory Section 20 questions; platform completion unconfirmed. Next: Mark Complete & Next and supply actual Section 21/23.
