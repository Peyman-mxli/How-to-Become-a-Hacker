# 20 — HTTP Utilities
[Module index](README.md) · [Expanded library](Section-20-HTTP-Utilities/README.md) · [Command reference](Tools/20-HTTP-Commands.md) · [Visual atlas](Assets/20-HTTP-Utilities.svg) · [Offline learning](Assets/20-HTTP-Utilities-Interactive.html)

## Objectives
Explore and test APIs with HTTP methods and payloads; inspect headers, response bodies and status; automate requests; handle authentication, uploads, downloads and custom headers. Use only authorized endpoints and synthetic data.

HTTP requests contain a method, target, headers and optional body. Responses contain status, headers and optional body. HTTPS adds TLS transport protection and server identity verification. GET retrieves, POST submits, PUT replaces, PATCH partially modifies, DELETE removes, HEAD retrieves metadata without response content, OPTIONS describes communication options. Actual API contracts govern behavior. GET is intended safe; PUT and DELETE are idempotent in intended effect, not necessarily identical responses.

## Curlie
Curlie wraps curl and provides HTTPie-inspired syntax and formatting; HTTPie is not a required underlying runtime. It exposes curl options. Source: curl -sS https://webinstall.dev/curlie | bash. -s suppresses progress, -S shows errors, pipe sends downloaded script to Bash. This immediately executes remote code; prefer reviewed release binary or inspect installer first. Color and formatting improve interactive inspection, not protocol capabilities or guaranteed speed.

## Postman
GUI and CLI API platform for REST, GraphQL, gRPC and collaboration, documentation, monitoring and testing. Source Linux commands: cd ~/Downloads; tar -xzvf ./postman-linux-x64.tar.gz; cd Postman; ./Postman. -x extract, -z gzip, -v verbose, -f filename; ./ executes a file in current directory. Verify architecture, source and archive before extraction. Existing Windows Postman can be reused. Signed-out lightweight API client supports local requests, with limitations on collaboration and collections; account creation can migrate local history into workspace. UI includes history, method/URL, Params, Authorization, Headers, Body, response status/time/size and body. Source urlscan.io example is a query to an external API, not permission to submit private URLs for scanning. Use local synthetic fixture instead. Tool speed depends on workload; no benchmark performed.

## Posting
Keyboard-centric terminal API client with local collections. Source: sudo apt install pipx -y; pipx install posting; mkdir myrequests && cd myrequests; posting. pipx isolates Python CLI apps; mkdir creates directory; && runs next command only on success. Current official docs distinguish Posting 3 (standalone Go binary, releases/Homebrew/go install) from Posting 2 (pipx/uv). Source pipx route is older generation, not current v3 installer. Use explicit --collection path rather than assuming cwd is automatically collection. F1 shows shortcuts in v3; version-specific keymaps differ. Source examples JSONPlaceholder POST and CVE API lookup illustrate response analysis, not exploit execution. Public services may change; use local fixture.

## Debugging and security
Distinguish Accept (desired response) from Content-Type (body format). Interpret 2xx success, 3xx redirection, 4xx client-side status, 5xx server-side status. Inspect TLS, DNS, route, timeout, auth, rate limit and body. Do not disable TLS validation; redact authorization, cookies, personal data and API keys from exports. Avoid retrying non-idempotent mutations blindly. Do not assume a 200 response proves correct authorization or business logic.

## References reviewed December 13, 2026
- https://github.com/rs/curlie
- https://webinstall.dev/curlie/
- https://learning.postman.com/docs/getting-started/installation/install-app/
- https://learning.postman.com/docs/getting-started/basics/using-api-client/
- https://learning.postman.com/docs/postman-cli/postman-cli-installation/
- https://posting.sh/guide/
- https://posting.sh/guide/migrating/
- https://pipx.pypa.io/latest/how-to/install-pipx.html
- https://httpie.io/docs/cli
- https://curl.se/docs/manpage.html (further reading)
No mandatory question or graded live practical shown; +10 displayed, earned XP unverified. No actual tool installation or API request performed.
