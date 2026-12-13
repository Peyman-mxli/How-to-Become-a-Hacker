# 22 — AI in the Terminal

[Module index](README.md) · [Expanded library](Section-22-AI-in-the-Terminal/README.md) · [Commands](Tools/22-Terminal-AI-Commands.md) · [Visual atlas](Assets/22-Terminal-AI.svg) · [Offline learning](Assets/22-Terminal-AI-Interactive.html)

## Objectives
Isolate Python dependencies, use LM Studio SDK for local inference, understand Markdown and structured output, connect Wave AI to a local endpoint, evaluate Warp and establish reproducible cross-platform settings.

The source creates a virtual environment using python3 -m venv . and activates it using source ./bin/activate. The dot means current directory; prefer a dedicated .venv subdirectory so project files and environment internals remain separate. -m invokes a Python module, source executes activation in the current shell, and activation changes PATH rather than creating a security sandbox. On Windows use python -m venv .venv and .venv/Scripts/Activate.ps1, or invoke the environment interpreter directly. Never weaken machine-wide execution policy just to activate.

Install the SDK with python -m pip install lmstudio. Source pip install lmstudio is equivalent when pip resolves to the intended environment. nvim mycode.py opens a file in Neovim; use :wq to save and quit after editing. Existing VS Code is also suitable. Start LM Studio and load a downloaded compatible model from Section 21, keep server local, then run:
```python
import lmstudio as lms
model = lms.llm("REPLACE_WITH_MODEL_IDENTIFIER")
result = model.respond("Explain the purpose of an authorized cybersecurity training lab.")
print(result.content)
```
import loads library, as aliases it, llm obtains a model handle, respond performs inference, content exposes generated text, print writes to stdout. Execute python mycode.py with the environment interpreter. Markdown is plain text formatting, not a guarantee of correctness. SDK structured responses accept response_format with a JSON Schema or compatible class; result.parsed provides structured data. Validate semantics independently, especially for security decisions; generation can fail or truncate. See example scripts.

## Wave Terminal
The course uses AI widget presets, selecting a model and server. Current Wave documentation marks older ai.json presets deprecated and uses Wave AI Modes (waveai.json). Open Settings > Wave AI Modes or wsh editconfig waveai.json. Merge a local mode into existing JSON, do not overwrite unrelated configuration. Current mode uses ai:apitype openai-chat, ai:model actual identifier, ai:endpoint full http://127.0.0.1:1234/v1/chat/completions (not just base URL), and placeholder ai:apitoken not-needed only for unauthenticated local server. Keep tools capability absent for initial chat-only use; do not grant file/shell access unnecessarily. Select the mode and send benign prompt. Verify actual destination and telemetry/settings before claiming privacy. Local model inference does not guarantee every app feature is offline. Legacy settings documented separately.

## Warp Terminal
Warp is a cross-platform terminal with IDE-like interface, AI command suggestions, explanations, debugging and collaboration. Source example ls -al lists all entries including hidden files in long format on Unix; review suggestions before executing. Historical source Linux filename warp-terminal_0.2025.04.23.08.11.stable.01_amd64.deb is not a current recommendation. Download verified current package from official site; cd ~/Downloads, inspect architecture, sudo apt install ./ACTUAL_FILENAME.deb, warp-terminal. Native Windows installer is appropriate for learner; no reinstall required.
The source's blanket Enterprise-only claim is historical: current Warp docs distinguish personal BYOK, custom inference endpoints and Enterprise managed BYOLLM. Eligibility, platform fees and routing depend on plan and product; arbitrary localhost compatibility and zero-cost usage not established. Prefer Wave or Python for free-first local inference.

## Cross-platform productivity
Version non-secret templates, use explicit per-OS scripts, consistent semantic shortcuts (not identical physical keys everywhere), preserve existing settings and backups. Test in scratch directory first; use keyboard navigation where helpful, not as a requirement. Never sync API tokens, private logs, model weights or credentials to GitHub/VPS. No automatic shell execution from AI.

## Status
No mandatory question or graded practical shown; +10 displayed, earned XP unverified. Module documentation complete; HTB completion evidence pending. No installs, inference, terminal configuration or project changes performed.

## References reviewed December 13, 2026
- https://docs.python.org/3/library/venv.html
- https://lmstudio.ai/docs/python
- https://lmstudio.ai/docs/python/llm-prediction/structured-response
- https://lmstudio.ai/docs/python/getting-started/authentication
- https://docs.waveterm.dev/waveai-modes
- https://docs.waveterm.dev/ai-presets
- https://docs.warp.dev/agents/inference/custom-inference-endpoint/
- https://docs.warp.dev/enterprise/enterprise-features/bring-your-own-llm/
