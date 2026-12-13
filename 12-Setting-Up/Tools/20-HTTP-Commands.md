# HTTP utilities command reference

Use the local fixture on 127.0.0.1:8766 from the expanded library. Examples are Bash unless indicated.

| Command / option | Meaning |
|---|---|
| curl --version | Installed curl and protocol capabilities |
| curl -i URL | Response headers and body |
| curl -I URL | HEAD request |
| curl -v URL | Diagnostic output, may reveal secrets |
| curl -sS URL | Hide progress, retain errors |
| curl -H 'Accept: application/json' URL | Request JSON response |
| curl -d '{"title":"demo"}' -H 'Content-Type: application/json' URL | POST JSON |
| curl -G --data-urlencode 'q=demo' URL | URL-encoded query |
| curl -F 'file=@demo.txt' URL | Multipart upload |
| curl -o demo.txt URL | Save output |
| curl --fail-with-body --max-time 5 URL | Error exit status, bounded time |
| curlie GET URL | Human-readable curl wrapper |
| http GET URL | HTTPie |
| pipx install NAME | Isolated Python CLI install |
| pipx ensurepath | Configure executable search path |
| posting --collection . | Open explicit local collection |
| tar -xzvf ARCHIVE | Extract gzip archive, verbose |
| ./Postman | Launch local binary |

Source installer pipe to Bash executes downloaded code; inspect before execution. Posting 3 is standalone; pipx installation remains Posting 2. Windows PowerShell use curl.exe. Never publish secrets or disable TLS validation routinely.
