# Terminal AI integration and structured output

The LM Studio SDK connects Python code to local model management and inference. HTTP-compatible clients use a different API surface. Confirm host, runtime, model identifier and configured authentication. Use bounded generation and synthetic prompts. SDK result.content is text; result.parsed provides structured values when response_format is supplied. JSON Schema validates shape, not truth, intent or authorization. Validate expected fields and facts, handle failure explicitly, and never execute model text.

For Wave use current waveai.json mode with full chat completion endpoint. Historical ai.json preset syntax differs. For Warp current custom inference eligibility depends on product/plan; do not assume local support or zero cost. Use Python or Wave for free-first learning. No benchmark or live integration test.
