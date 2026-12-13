# Local AI command reference

| Command | Purpose |
|---|---|
| cd ~/Downloads | Enter download directory |
| ls -lh *AppImage | Inspect downloaded AppImage filename |
| chmod u+x FILE.AppImage | Add owner executable permission |
| ./FILE.AppImage | Run verified Linux executable |
| lms --help | Discover installed CLI options |
| lms server start | Start local API server |
| lms server stop | Stop server |
| curl http://127.0.0.1:1234/v1/models | List local model IDs |
| curlie GET http://127.0.0.1:1234/v1/models | Inspect readable response |
| curl -H 'Content-Type: application/json' --data-binary @request.json http://127.0.0.1:1234/v1/chat/completions | Send JSON completion request |
| python local_chat.py MODEL_ID | Run optional local Python client |
| Get-FileHash -Algorithm SHA256 -Path FILE | Calculate file hash |
| Get-Date | Read actual system date, not model prediction |

Use exact file/model names, confirm local server port, replace placeholders in request.json. On Windows use curl.exe instead of curl alias. -H sets header; --data-binary @ reads file bytes and implies POST. Keep API loopback-only and stop after practice. No commands executed.
