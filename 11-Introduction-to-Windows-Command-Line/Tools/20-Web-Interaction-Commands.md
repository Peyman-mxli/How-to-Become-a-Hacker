# Section 20 — Web Interaction Command Reference

[Lesson](../20-Interacting-With-The-Web.md)

Examples are illustrative. Use only authorized resources. Run one command at a time in the relevant shell.

| Command | Purpose / interpretation |
|---|---|
| `$PSVersionTable.PSVersion` | Installed running shell version |
| `Get-Help Invoke-WebRequest -Full` | Local full help |
| `Get-Command curl -All` | Detect alias versus executable |
| `Get-Command curl.exe -ErrorAction SilentlyContinue` | Check native executable |
| `$r = Invoke-WebRequest -Uri "https://example.com" -Method Get -UseBasicParsing` | Retrieve an approved public page once |
| `$r \| Get-Member` | Inspect response type and members |
| `$r.StatusCode` | Numeric HTTP result |
| `$r.Headers` | Response metadata |
| `$r.Content` | Body |
| `$r.RawContent` | Textual status/headers/body representation |
| `$r \| Format-List Images` | Display image references if available |
| `$r.Links` | HTML link references if available |
| `Invoke-WebRequest -Uri "https://example.com" -Method Head -UseBasicParsing` | Headers-only request |
| `Test-Path -LiteralPath $dest` | Check destination before writing |
| `Invoke-WebRequest -Uri "https://example.com" -UseBasicParsing -OutFile $dest` | Save approved body to prepared path |
| `Get-Item -LiteralPath $dest` | Verify file exists and inspect size |
| `Get-FileHash -LiteralPath $dest -Algorithm SHA256` | Calculate fingerprint |
| `Invoke-RestMethod -Uri $approvedApi` | Parsed API data from an authorized endpoint |

## Parameters from lesson help

| Parameter | Role |
|---|---|
| Uri | Resource identifier |
| Method | HTTP verb |
| Body / InFile | Request data or request body file |
| ContentType / Headers | Request media type and metadata |
| Credential / UseDefaultCredentials | Approved authentication |
| Certificate / CertificateThumbprint | Client certificate selection where supported |
| SessionVariable / WebSession | Store/reuse session state |
| OutFile / PassThru | Write body; optionally also emit object where supported |
| TimeoutSec / MaximumRedirection | Bound connection/request timing and redirects, version dependent |
| Proxy / ProxyCredential / ProxyUseDefaultCredentials | Approved proxy options |
| DisableKeepAlive | Request nonpersistent connection behavior |
| TransferEncoding | Requested transfer encoding where supported |
| UserAgent | Client identification |
| UseBasicParsing | Avoid legacy HTML parsing in 5.1; basic parsing is default in 6+ |

Do not assume all options are available in every edition. Check local help. WebClient.DownloadFile is legacy; its arguments are source URI and destination path, and it is not recommended for new .NET code. Python's loopback static-server example is in the transfer guide. No actual commands have yet been verified.

## References
- [Windows PowerShell 5.1 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-5.1)
- [PowerShell 7 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-7.5)
- [Invoke-RestMethod](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-restmethod)
- [.NET WebClient deprecation](https://learn.microsoft.com/en-us/dotnet/core/compatibility/networking/6.0/webrequest-deprecated)
- [Python HTTP server](https://docs.python.org/3/library/http.server.html)
