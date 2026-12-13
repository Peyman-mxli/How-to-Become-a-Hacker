# cURL — HTTP command line
Check curl --version and curl --help all. On Ubuntu use apt-cache policy curl and sudo apt install curl only if missing. On Windows use curl.exe to avoid PowerShell alias ambiguity.
Start chapter 09 fixture.
```bash
curl -i http://127.0.0.1:8766/health
curl -sS -H 'Accept: application/json' http://127.0.0.1:8766/health
curl -G --data-urlencode 'q=training example' http://127.0.0.1:8766/search
curl -i -H 'Content-Type: application/json' -d '{"title":"demo"}' http://127.0.0.1:8766/items
curl -fS -o demo.txt http://127.0.0.1:8766/file
```
-i includes headers; -s silent, -S errors; -H custom header; -G appends encoded data to GET query; -d supplies body and implies POST; -f reports HTTP errors as failure; -o output filename. -v shows diagnostic headers and can leak secrets; -I requests HEAD; -L follows redirects; -F sends multipart form; --max-time caps total time; --fail-with-body returns error exit code while retaining body (check version). Use explicit output paths and check overwrite risk. Avoid -k for TLS errors.
Expected fixture health JSON, search echo, 201 item response and synthetic file. Upload example: curl -F 'file=@demo.txt' http://127.0.0.1:8766/upload (fixture counts bytes, not a production upload handler). Review status and exit code separately. Reference https://curl.se/docs/manpage.html
