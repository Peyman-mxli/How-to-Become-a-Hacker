# Safe Web File Transfers and Integrity

[Section 20](../20-Interacting-With-The-Web.md)

## Scope and trust

Transfer only authorized benign files. An HTTP download is a file write, not execution. Verify the source, path, size and expected hash or signature before use. HTTPS protects traffic in transit, not the safety of a malicious publisher. A digest without an independently trusted expected digest is only a fingerprint. Never disable endpoint controls, bypass restrictions or run a downloaded script automatically.

## Optional local-only exercise

Use a local Windows PowerShell terminal, not a remote SSH target. Use an existing Python installation. Create an unused training directory only after confirming absence. Execute each step after inspecting the preceding result.

```powershell
$root = Join-Path $env:TEMP "HTB-S20-Training"
Test-Path -LiteralPath $root
```

If False, create it and a harmless text file:
```powershell
New-Item -ItemType Directory -Path $root
Set-Content -LiteralPath (Join-Path $root "lesson.txt") -Value "HTB Section 20 training fixture"
Get-FileHash -LiteralPath (Join-Path $root "lesson.txt") -Algorithm SHA256
```

In a separate local terminal with Python installed, bind only to loopback and share only the dedicated directory:
```powershell
python -m http.server 8000 --bind 127.0.0.1 --directory "$env:TEMP\HTB-S20-Training"
```

-m runs the named Python module; 8000 is the TCP listening port; --bind limits exposure; --directory selects content to serve. The server is for local development, not production. If the port is occupied, stop and select an unused port rather than terminating unknown processes. No firewall changes are needed.

In the original local shell, retrieve the fixture:
```powershell
$r = Invoke-WebRequest -Uri "http://127.0.0.1:8000/lesson.txt" -UseBasicParsing -Method Get
$r.StatusCode
$r.Content
$copy = Join-Path $root "downloaded.txt"
Test-Path -LiteralPath $copy
```

If False:
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8000/lesson.txt" -UseBasicParsing -OutFile $copy
Get-Item -LiteralPath $copy | Select-Object Name,Length
(Get-FileHash -LiteralPath $copy).Hash -eq (Get-FileHash -LiteralPath (Join-Path $root "lesson.txt")).Hash
```

Expected status 200 and hash comparison True; these are predictions, not observed outputs. Stop the Python server with Ctrl+C in its own terminal. Remove only the two training files and then the empty dedicated directory; verify absence. Do not recursively delete an unexpected directory.

## Legacy alternative

The supplied lesson demonstrates a .NET WebClient instance and its DownloadFile(uri, destination) method. It blocks until complete or throws. WebClient is obsolete for new applications; use HttpClient or the web cmdlets. A different client does not grant extra authorization.

## Logs and errors

A transfer can produce server access logs, endpoint file telemetry, DNS queries, firewall or proxy events and PowerShell logs when enabled. Local network activity can also be monitored. 404 may mean a bad path; 403 may indicate access policy; a refused connection may mean no listener; mismatched hashes require investigation, not execution.

## References
- [Windows PowerShell 5.1 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-5.1)
- [PowerShell 7 Invoke-WebRequest](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-7.5)
- [Invoke-RestMethod](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-restmethod)
- [.NET WebClient deprecation](https://learn.microsoft.com/en-us/dotnet/core/compatibility/networking/6.0/webrequest-deprecated)
- [Python HTTP server](https://docs.python.org/3/library/http.server.html)
