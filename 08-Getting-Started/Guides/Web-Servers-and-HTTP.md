# Web servers and HTTP

[Lesson](../05-Common-Terms.md). Browser -> web server/reverse proxy -> app server -> framework -> database; some roles combined. Apache [docs](https://httpd.apache.org/docs/), Nginx [docs](https://nginx.org/en/docs/), IIS [docs](https://learn.microsoft.com/en-us/iis/), Caddy [docs](https://caddyserver.com/docs/), Gunicorn [docs](https://docs.gunicorn.org/) WSGI server. HTTP request method/path/version/headers, response status/headers/body. [HTTP RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). 80 HTTP, 443 HTTPS, nonstandard ports possible, HTTP/3 QUIC UDP. Attack surface includes login, API, forms/search, uploads, dependencies, session and config.
```http
GET /health HTTP/1.1
Host: localhost:5000
Accept: application/json
```
```http
HTTP/1.1 200 OK
Content-Type: application/json

{"status":"ok"}
```
Illustrative. Safe local demo in NEW empty disposable directory, choose unique name if exists; > overwrites index.html:
```bash
mkdir -p "$HOME/htb-http-demo"
cd "$HOME/htb-http-demo"
printf 'Hello from my local web server\n' > index.html

python3 -m http.server 8000 --bind 127.0.0.1
```
```bash
curl -i http://127.0.0.1:8000/
```
Second terminal same guest; curl -i headers, Python -m module, --bind loopback, 8000 port. Expected body Hello from my local web server. Ctrl+C stops. Never serve sensitive directory, Python simple server not production. If port already used choose another local port and update URL; if curl fails check process, binding and same environment. No installation/execution claimed. [Python docs](https://docs.python.org/3/library/http.server.html). UniTrack Flask may use WSGI behind proxy, ProTrack-MX React frontend/Supabase API; conceptual only, no actual deployment claims.