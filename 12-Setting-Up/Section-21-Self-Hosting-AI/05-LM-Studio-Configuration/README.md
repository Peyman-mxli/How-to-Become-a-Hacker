# LM Studio configuration and modes

Source shows User, Power User and Developer modes. Current official mode docs describe User and Developer; Power User availability depends on release. User simplifies chat; Developer exposes advanced loading and inference options. Select downloaded model in top model selector (current docs mention Ctrl+L on Windows/Linux in supported versions), start new chat, open settings sidebar. Discover/search downloads models from supported repositories. Developer/server page starts API.

## Configuration
| Setting | Meaning | Conservative first trial |
|---|---|---|
| Context length | Token budget / cache | 2048–4096 |
| GPU offload | Layers assigned to compatible GPU | Auto or CPU fallback |
| Temperature | Sampling diversity | 0.2 for factual-style exercise |
| Max output tokens | Generation cap | 100–256 |
| System prompt | Instructions/context | Simple and explicit |

Labels, defaults and allowed values vary. A lower temperature does not ensure truth; context size is not storage size. Record exact model, quantization, runtime, context and measured tokens/sec if available. Use same prompt to compare settings one at a time. Stop/unload model to release resources. Avoid automatic startup or LAN binding unless needed. Current CLI lms can manage models/server; inspect lms --help and lms server --help rather than assuming installation or PATH. References https://lmstudio.ai/docs/app/user-interface/modes ; https://lmstudio.ai/docs/cli
