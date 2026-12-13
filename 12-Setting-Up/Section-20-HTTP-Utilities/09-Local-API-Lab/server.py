from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
import json

class Handler(BaseHTTPRequestHandler):
    def send_data(self, status, payload, content_type="application/json"):
        body = json.dumps(payload).encode() if content_type == "application/json" else payload
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/health":
            self.send_data(200, {"status": "ok"})
        elif url.path == "/search":
            self.send_data(200, {"q": parse_qs(url.query).get("q", [""])[0]})
        elif url.path == "/file":
            self.send_data(200, b"training only\n", "text/plain")
        elif url.path == "/auth":
            ok = self.headers.get("Authorization") == "Bearer training-only"
            self.send_data(200 if ok else 401, {"authorized": ok})
        else:
            self.send_data(404, {"error": "not found"})

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 <= length <= 65536:
                self.send_data(413, {"error": "size limit"})
                return
            body = self.rfile.read(length)
            if self.path == "/items":
                obj = json.loads(body)
                if not isinstance(obj, dict):
                    raise ValueError("object required")
                self.send_data(201, {"item": obj, "persisted": False})
            elif self.path == "/upload":
                self.send_data(200, {"received_bytes": len(body), "stored": False})
            else:
                self.send_data(404, {"error": "not found"})
        except (ValueError, UnicodeError):
            self.send_data(400, {"error": "invalid input"})

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8766), Handler).serve_forever()
