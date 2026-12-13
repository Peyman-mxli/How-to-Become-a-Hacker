# Local API security and troubleshooting

| Symptom | Check |
|---|---|
| Connection refused | Server toggle, port, loopback address |
| Model not found | GET /v1/models, exact identifier |
| HTTP 400 | JSON schema, supported options, model |
| HTTP 401 | Configured authentication |
| Slow response | Model load, CPU/GPU, context and output limit |
| Out of memory | Smaller model, shorter context, free RAM |
| Wrong answer | Independent factual verification |

Never expose unauthenticated inference publicly. Local apps may still access loopback; use configured auth where needed. Disable external tools for offline training. Treat model output as untrusted; no automatic command execution. Redact logs, tokens and prompts. Stop server and unload model after practice. No network or runtime test performed.
