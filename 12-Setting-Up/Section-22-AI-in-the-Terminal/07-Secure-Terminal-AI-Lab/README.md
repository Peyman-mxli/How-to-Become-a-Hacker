# Secure terminal AI capstone
Optional exercise, using only synthetic inputs and a local model. No HTB graded practical or cloud service required.

## Prerequisites
Supported LM Studio runtime and downloaded small model; dedicated Python venv; optional Wave Terminal. Keep server on loopback and verify actual model identifier. Prefer native Windows apps together on the learner's system. Do not change firewall or expose port 1234.

## Procedure
1. Run model-list HTTP request from Section 21; record sanitized ID and server status.
2. Run mycode.py with exact identifier; compare explanation with trusted course material.
3. Run structured_demo.py; expected status 401 and summary text. Validate exact status, review summary independently. If model cannot produce structured output, stop and document limitation.
4. Optionally merge Wave example mode after backing up settings; select local mode and ask to explain a benign command such as Get-ChildItem. Do not enable tools or execute suggestions automatically.
5. Run platform inventory script; review missing tools without installing unnecessarily.
6. Stop local server, unload model, close app; restore backed-up configuration if needed.

## Threat model
Prompt injection can come from logs, files or terminal output. Treat model output as untrusted data. Do not send credentials, visitor photos, private code or production logs. Never wire free-form generated text to a shell. If future automation is needed, use a narrow allowlist, explicit human review, structured validation and least privilege. Local API is reachable by other local processes; configure authentication as appropriate.

## Review questions
What does venv isolate? Python dependencies, not OS security. Why is schema validation insufficient? Correct shape can contain false claims. Why use full Wave endpoint? Current mode expects request path. Why distinguish local model from local agent? An agent can still contact cloud services or external tools. What is evidence of successful inference? Actual returned response and verified model/server activity, not documentation alone.

No runtime test, installation, local model execution or configuration change performed.
