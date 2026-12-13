"""Optional loopback-only LM Studio demo. No model output is executed."""
import json
import os
import sys
from urllib.request import Request, urlopen, ProxyHandler, build_opener
from urllib.error import HTTPError, URLError

BASE = "http://127.0.0.1:1234/v1"
# Avoid forwarding local training requests via environment proxies.
opener = build_opener(ProxyHandler({}))

def request(path, payload=None):
    headers = {"Accept": "application/json"}
    token = os.environ.get("LM_STUDIO_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = Request(BASE + path, data=data, headers=headers)
    with opener.open(req, timeout=180) as response:
        return json.load(response)

def main():
    models = request("/models")
    ids = [item["id"] for item in models.get("data", []) if "id" in item]
    if len(sys.argv) != 2 or sys.argv[1] not in ids:
        print("Choose a returned model identifier:")
        print("\n".join(ids))
        return 2
    result = request("/chat/completions", {
        "model": sys.argv[1],
        "messages": [{"role": "user", "content": "Explain HTTP GET in one sentence."}],
        "temperature": 0.2,
        "max_tokens": 100,
        "stream": False,
    })
    print(result["choices"][0]["message"]["content"])
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except HTTPError as exc:
        print("Local server HTTP error:", exc.code, file=sys.stderr)
        sys.exit(1)
    except (URLError, TimeoutError, ValueError, KeyError, IndexError) as exc:
        print("Local request or response failed:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
