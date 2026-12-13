Assistant: ollama-qwen2.5-coder-7b-docs (collected with collect.py)
Model: qwen2.5-coder-7b-12k (qwen2, 7.6B, Q4_K_M)
Endpoint: http://localhost:11434/v1 (OpenAI-compatible chat API)
Mode: new conversation per question, documentation from context/api_docs/<id>.md placed before each prompt, no system prompt
Temperature: server default

Log:
- 2026-12-11: saved 24 replies (runs=1, only=all), over three launches; the first two were stopped by a session end and a hard shutdown, and collect.py skips replies already saved
- 2026-12-13: saved 1 reply (q005), replacing a file that held only NUL bytes after a hard shutdown on 2026-12-11
