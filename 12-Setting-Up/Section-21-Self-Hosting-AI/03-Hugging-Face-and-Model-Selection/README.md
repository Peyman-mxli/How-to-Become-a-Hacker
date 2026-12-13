# Hugging Face and model selection

Hugging Face Hub hosts model repositories, model cards, datasets and files; it is not necessary to use its cloud inference service. Inspect original publisher, license, base model, architecture, intended languages, limitations, revision and compatible file. Open-weight does not necessarily mean unrestricted open-source licensing. Avoid untrusted executable model code and unnecessary remote-code execution; GGUF still requires a patched parser/runtime.

## Example candidates, not a latest-model ranking
- Qwen2.5-3B-Instruct: official GGUF Q4_K_M approximately 2 GB; reasonable multilingual starter, check license (Qwen 3B uses its model-specific terms).
- Llama family: select actual instruct variant and review Meta license, size and compatibility; source does not uniquely identify checkpoint.
- Gemma 3 4B QAT: source model discovery example; check Gemma terms, quantized artifact and supported runtime, do not assume vision support for every conversion.

Use LM Studio Discover, search model name, inspect compatibility estimate, choose small quantized file, download once and load. Record exact repository, file, revision, license and hash where available. Optional file check: Get-FileHash -Algorithm SHA256 -Path PATH in PowerShell or sha256sum FILE in Linux; compare with trusted expected hash, not merely a self-generated value. Do not commit downloaded weights to study repo. No download performed.
References: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF ; https://huggingface.co/docs/hub/models ; https://lmstudio.ai/docs/app/basics
