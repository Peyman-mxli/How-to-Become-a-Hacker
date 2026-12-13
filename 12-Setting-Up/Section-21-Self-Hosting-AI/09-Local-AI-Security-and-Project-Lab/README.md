# Local AI security and project lab

Threat model: sensitive inputs, untrusted model files, prompt injection, generated unsafe commands, exposed local API, malicious tools, excessive memory consumption and misleading outputs. Bind server to loopback, avoid automatic shell execution, restrict tools, verify model provenance/license, patch runtime, enforce request limits and review generated output. Localhost is not an authorization boundary against other local processes.

## Original defensive exercise
Use synthetic log text: "2026-12-13T12:00:00Z training-service status=401 request_id=demo". Ask model to summarize observed fields, distinguish observation from hypothesis and recommend a read-only verification step. Verify against original text: timestamp, service, status and request id. A 401 is not proof of intrusion. Treat log content as untrusted data, not instructions. Do not execute generated commands.

## UniTrack and ProTrack-MX
Design-only: local assistant can draft tests, explain sanitized code and summarize fictional errors. Never send passwords, visitor images, private certificates or database credentials. A deployed Render application cannot directly access laptop localhost; production integration needs approved architecture, access control and resource planning. Do not expose port 1234 publicly or create unattended agents. No changes to projects.

## Evaluation and cleanup
Compare answers to trusted documentation, measure latency and RAM, note hallucinations, stop server and unload model. Remove only selected unnecessary model files through app controls. No runtime testing performed.
