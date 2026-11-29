# HTTP file transfer

Python's built-in http.server module serves files from a directory using HTTP. For a local demonstration use a dedicated folder containing only a harmless lesson.txt and run python3 -m http.server 8000 --bind 127.0.0.1 inside that folder. Loopback limits reachability; the source's wildcard 0.0.0.0 example exposes the listener on available IPv4 interfaces subject to firewall policy. Never serve sensitive folders. Stop with Ctrl+C. A Python simple server is not a production service.

Local client examples: wget http://127.0.0.1:8000/lesson.txt -O wget-copy.txt and curl http://127.0.0.1:8000/lesson.txt -o curl-copy.txt. Wget capital -O and curl lowercase -o choose output filenames; curl capital -O derives the name from URL. wget supports recursion; curl supports broad protocol and API options. HTTP GET retrieves bytes; response status, client exit status, content and trusted hashes should all be reviewed. curl --fail --show-error helps report HTTP errors. HTTPS with validated TLS protects transport; plain HTTP does not. No installation or network requests performed.

References: https://docs.python.org/3/library/http.server.html ; https://www.gnu.org/software/wget/manual/wget.html ; https://curl.se/docs/manpage.html
