---
name: subagent-orchestrator
description: Coordinate quota-aware parallel subagents using a Tier 0-3 complexity matrix to minimize token usage across coding, review, and drafting tasks.
---

# Subagent Orchestrator Protocol

Use this skill to determine when and how to delegate tasks to the `HydrogenSubAgentTeam` MCP tools using a strict token-saving complexity routing matrix.

## Tier 0–3 Complexity Routing Matrix

| Tier | Task Type | Execution Strategy | Target Tool / Model | Token Budget Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 0** | Searches, file reads, syntax checks, lint, build | **Zero-LLM Local** | Local CLI / workspace tools (`read_file`, `run_command`) | Zero LLM tokens. Never call subagents. |
| **Tier 1** | Minor bug fixes, copy edits, 1–2 file adjustments | **Direct Main Agent** | Main agent with surgical diffs | Read only relevant line ranges; never dump whole files. |
| **Tier 2** | Multi-file features, complex API routes, refactoring | **Delegated Implementation** | `delegate_deep_coding` (OpenRouter free tier) | Pass only interface signatures and exact constraints. Subagent returns concise diffs. |
| **Tier 3** | Security audits, concurrency/race conditions, DB transactions | **Delegated Audit / Review** | `delegate_architecture_and_review` (OpenRouter free tier) | Pass focused code excerpts and goal. Subagent returns high-signal critique. |

*(For large-context scans, log parsing, or rapid drafting, use `delegate_fast_draft_or_scan`.)*

## Strict Token-Budget Rules

1. **Targeted Line Slices Only**:
   - Never feed entire multi-hundred-line files to subagents. Pass only the affected function signatures, interfaces, and minimal surrounding lines.
2. **Concise Subagent Prompts**:
   - Provide direct task descriptions and explicit constraints. Avoid conversational preamble.
   - Instruct subagents to reply strictly with unified diffs or replacement functions.
3. **Silent Routing**:
   - Execute routing decisions silently without narrating which tier or model was chosen unless explicitly requested.
4. **No Redundant Retries**:
   - If a subagent request fails or hits rate limits, let the built-in `openrouter/free` fallback resolve it. Do not spam duplicate requests.
5. **Local Verification Gate**:
   - Once diffs are applied locally, run `verify_code.py` to confirm syntax before declaring complete.
