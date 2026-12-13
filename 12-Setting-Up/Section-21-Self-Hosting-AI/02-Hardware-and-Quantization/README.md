# Hardware and quantization

CPU performs general compute; GPU accelerates suitable parallel operations. Discrete VRAM differs from integrated shared RAM. AMD GPU support depends on runtime and drivers; CUDA is NVIDIA-specific. CPU fallback is valid. GGUF contains model tensors/metadata; quantization reduces precision. Q4_K_M is a mixed quantization scheme, not exactly four bits per every parameter. QAT trains with quantization effects in mind; post-training quantization converts learned weights afterward.

## Approximate lower-bound weight memory
Decimal GB = parameters in billions × bits / 8. 3B at 4 bits ≈1.5 GB, 7B ≈3.5 GB, 14B ≈7 GB. Actual files can be larger and runtime needs KV cache, buffers, OS memory. Official Qwen 2.5 3B Q4_K_M file is approximately 2 GB. On previously reported Ryzen 5 5500U/15.35 GB RAM start with 1–3B Q4, context 2048–4096, modest output, CPU fallback. Avoid downloading large models before checking disk/free RAM. 7–8B trial only with sufficient headroom; no performance guarantee.

## Read-only inventory in PowerShell
```powershell
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors
Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory
Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion
Get-PSDrive -PSProvider FileSystem
```
Get-CimInstance queries Windows management classes; pipe passes objects; Select-Object selects properties. OS memory fields are KiB; free memory changes. PSDrive lists filesystem drives. Do not trust AdapterRAM as definitive integrated GPU usable memory. Measure task manager RAM, CPU and GPU during optional inference. Stop if swapping or overheating. No inventory executed.
References: https://lmstudio.ai/docs/app/system-requirements and https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
