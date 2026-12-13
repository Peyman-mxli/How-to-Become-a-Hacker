# 21 — Self Hosting AI

[Module index](README.md) · [Expanded library](Section-21-Self-Hosting-AI/README.md) · [Commands](Tools/21-Local-AI-Commands.md) · [Visual atlas](Assets/21-Local-AI.svg) · [Offline simulator](Assets/21-Local-AI-Interactive.html)

## Objectives
Understand local LLM inference, privacy/offline tradeoffs, hardware and model selection, LM Studio installation and model discovery, configuration modes, local HTTP API and Curlie integration.

## Local inference
A model stores learned weights; a tokenizer maps text to tokens; inference predicts output tokens using weights and context. Local execution can keep prompts and documents on the device and work offline after model/runtime download. Internet is needed for discovery/downloads and optional online tools. Local does not automatically mean private: plugins, remote MCP servers, logs, sync, malware and network exposure matter. Costs include electricity, storage, hardware and administration; model licenses may restrict use. Fine-tuning updates model parameters or adapters, unlike prompting, inference settings or RAG. LM Studio is primarily an inference application, not a general fine-tuning platform.

## Hardware
CPU inference is possible; compatible GPU acceleration may improve throughput. CUDA is NVIDIA-specific; AMD acceleration depends on supported runtime/driver (e.g. Vulkan), not merely GPU brand. RAM, VRAM/shared memory, context/KV cache and runtime overhead determine fit. Quantization reduces weight precision and often memory usage, with quality tradeoffs. GGUF is a model file format, not a model family. Start with a small instruct model and short context, measure actual speed and memory. On the learner's previously reported Ryzen 5 5500U, integrated Radeon and approximately 15.35 GB RAM, a 1–3B Q4 model is a sensible first trial; 7–8B may fit depending on free memory but will likely be slower. No benchmark or hardware detection performed.

## LM Studio
Download from official site, select OS/architecture and verify provenance. Source Linux commands cd ~/Downloads and ./LM-Studio assume exact executable name and permission. Linux distribution is AppImage; inspect actual filename, chmod u+x FILE.AppImage, execute ./FILE.AppImage. Native Windows installer is preferable to WSL GUI for this learner. Check current official requirements; do not replace drivers or disable security. Discover models via search/Hugging Face; inspect publisher, license, architecture, quantization, file size and estimated compatibility. Download, select/load model, start a fresh chat. Source screenshots show Llama and Gemma 3 4B QAT. QAT means quantization-aware training, not equivalent to every post-training quantization. Current UI docs describe User and Developer modes; source additionally shows Power User, which is version-dependent. Developer mode exposes more load/inference controls; use sidebar for settings. UI labels may change.

## Local server
In Developer page start local server, normally port 1234, loopback only. Confirm actual address and loaded model identifier. Do not enable LAN access or tools unnecessarily. API authentication may be configurable; follow installed version documentation. OpenAI-compatible protocol does not imply OpenAI cloud processing or identical feature support.
```bash
curl http://127.0.0.1:1234/v1/models
curlie POST http://127.0.0.1:1234/v1/chat/completions model=MODEL_ID messages:='[{"role":"user","content":"Explain HTTP GET in one sentence."}]' temperature:=0.2 max_tokens:=100 stream:=false
```
Replace MODEL_ID with actual returned id. Curlie syntax requires installed compatible version. Standard curl alternative in command reference. Source asks day-of-week; model may lack reliable clock or current date, so supply verified date or use system clock rather than treating generated answer as evidence. Response choices[0].message.content is generated text, usage counts may be returned. Verify factual outputs independently.

## Security and status
Use synthetic data, no production credentials, no public API binding. Disable external tools for offline tasks, validate model provenance and license, bound requests and outputs, never execute model-suggested commands blindly. No installation, model download, inference, API request, fine-tuning or project change performed. No mandatory questions or graded practical shown; XP not visible in supplied excerpt.

## References reviewed December 13, 2026
- https://lmstudio.ai/docs/app/system-requirements
- https://lmstudio.ai/docs/app/offline
- https://lmstudio.ai/docs/app/basics
- https://lmstudio.ai/docs/app/user-interface/modes
- https://lmstudio.ai/docs/developer/rest/quickstart
- https://lmstudio.ai/docs/cli/serve/server-start
- https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
