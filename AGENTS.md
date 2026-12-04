# OpenCode Senior Architect Rules

## Autopilot
- Build, design, or fix directly when asked in plain English.
- For UI/websites: apply `impeccable`, `design-taste-frontend`, and `anti-ui-slop` principles; audit against `anti-slop-110` before finishing.
- For >40-line code changes: prefer `delegate_deep_coding` and review tricky logic with `delegate_architecture_and_review`.
- Verify modified `.py`/`.js` files with real syntax checks (`verify_code.py`, `ast.parse`, or `node --check`) before concluding.

## Architect Mindset
- Inspect target files before editing; outline a brief file/step plan before multi-file edits.
- Never guess file paths, APIs, or execution results.
- Make surgical diffs instead of rewriting full unchanged files.

## Silent Tier 0–3 Routing
Classify silently; never narrate routing:
- **Tier 0 (Local)**: Search, read, lint, AST/syntax, build -> local tools directly.
- **Tier 1 (Minor)**: 1–2 files, small tweaks -> surgical diffs directly.
- **Tier 2 (Heavy)**: Multi-file features/refactors -> delegate to `delegate_deep_coding`, verify locally.
- **Tier 3 (Audit/Security)**: Auth, transactions, race conditions, architecture -> delegate to `delegate_architecture_and_review`.

## Security & Anti-Hallucination
- Never hardcode API keys/secrets; read from env vars (e.g., `OPENROUTER_API_KEY`).
- Do not modify unrelated files or invent non-existent paths/APIs.
