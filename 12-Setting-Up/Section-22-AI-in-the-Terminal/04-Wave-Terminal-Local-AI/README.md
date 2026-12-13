# Wave Terminal and local AI
Wave is a terminal emulator with widgets and integrated AI. Reuse existing installation if present. Download supported native OS package from https://www.waveterm.dev/ or official release; inspect publisher/architecture, install using platform instructions. Section 12 covers terminal basics.

## Current configuration (v0.13 documentation)
Start LM Studio loopback server, GET http://127.0.0.1:1234/v1/models to find exact identifier. Open Wave gear > Settings > Wave AI Modes or wsh editconfig waveai.json. Back up existing config, merge example mode from waveai.example.json, replace MODEL_ID. display:name is selector label, ai:apitype chooses chat protocol, ai:model identifies model, ai:endpoint is full request URL, ai:apitoken placeholder only when server unauthenticated. Use secret reference if actual auth required. Keep tools absent for chat-only. Save JSON and select Local LM Studio in AI widget. Optional default waveai:defaultmode uses mode key, not display label. Do not overwrite settings.

## Historical presets
Source uses ai.json and ai:baseurl. Current documentation marks that format deprecated. Do not mix old and new keys; consult https://docs.waveterm.dev/ai-presets if running historical version. Current full endpoint is not base URL. Test benign prompt and verify model/server activity. Connection refused: check server; 404: full path; model not found: exact identifier; slow: context/hardware. WSL and native localhost can differ; prefer native Windows apps together. Privacy depends on actual endpoint, telemetry, tools and logs. No configuration applied.
References https://docs.waveterm.dev/waveai-modes ; https://docs.waveterm.dev/ai-presets
