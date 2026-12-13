# Local API and Curlie

Start server from Developer page, bind to loopback and confirm displayed port (normally 1234), load chosen model. API uses HTTP and JSON; OpenAI-compatible endpoints are local implementation, not OpenAI service. If authentication enabled, use a private token in approved secret storage.

```bash
curl -sS http://127.0.0.1:1234/v1/models
curlie GET http://127.0.0.1:1234/v1/models
curlie POST http://127.0.0.1:1234/v1/chat/completions model=MODEL_ID messages:='[{"role":"user","content":"Explain HTTP GET in one sentence."}]' temperature:=0.2 max_tokens:=100 stream:=false
```
Replace MODEL_ID with returned model id. GET lists models, POST requests generation. Curlie field=value string, field:=JSON typed data; messages array contains role/content. temperature controls sampling, max_tokens caps output, stream false returns complete JSON. Verify syntax against installed Curlie; see Section 20 tool library. Standard curl can send a JSON file with -H 'Content-Type: application/json' --data-binary @request.json. Response typically includes choices[0].message.content, finish_reason and usage. Example generated text is illustrative and must be verified.

## CLI and errors
If lms available, lms server start starts server; lms server stop stops it. Check help for flags; do not enable external bind. Connection refused: server/port; 400: invalid JSON/model/parameters; 401: configured authentication; 404: endpoint mismatch; long response: loading or slow inference, not necessarily network failure. WSL localhost behavior differs; prefer native PowerShell curl.exe and Windows app. Stop server after practice. No request sent.
References https://lmstudio.ai/docs/developer/rest/quickstart ; https://lmstudio.ai/docs/cli/serve/server-start ; https://github.com/rs/curlie
