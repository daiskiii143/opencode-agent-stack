---
name: parallel-swarm
description: "Execute high-throughput parallel multi-agent workflows using native run-workflow with flash workers and isolated workspaces for code reviews, multi-bug fixes, or UI audits."
---

# Parallel Swarm Orchestrator (`parallel-swarm`)

Use this skill when a task requires fanning out across many files, inspecting multiple modules simultaneously, or running parallel audits without congesting the main coordinator's conversation turn.

## Core Capabilities

1. **Orchestrated Parallelism via `run_workflow`**:
   - For batch refactoring across dozens of files, independent bug investigations, or comprehensive site audits, use Python workflow scripts executed via `run_workflow`.
2. **Lightweight `flash` Workers**:
   - Use `flash` or `flash_lite` subagents for worker tasks that parse logs, extract AST nodes, inspect accessibility contrast, or check syntax across file clusters.
3. **Workspace Isolation Modes**:
   - **`workspace: "inherit"`** (Read-Only/Verifiers): Ideal for parallel readers, linter scanners, and auditors that do not write back.
   - **`workspace: "share"`**: For worker tasks sharing the parent repository worktree.
   - **`workspace: "branch"`**: For autonomous fixers that test disruptive refactors in an isolated clone before merging into the main working copy.

## Standard Swarm Patterns

### Pattern A: Multi-File Code & Security Review
```python
# Fan-out read-only review script across modified modules
import json

files_to_review = ["src/auth.ts", "src/billing.ts", "src/api.ts"]
# Delegate analysis in parallel, aggregate findings, return structured JSON
```

### Pattern B: Multi-Bug Fan-Out
1. Lead agent analyzes the bug list and partitions tickets into independent domains.
2. Fan out targeted subagents (`flash` or `self`) to investigate stack traces and suggest diffs.
3. Coordinator aggregates the subagent diffs, applies them sequentially, and runs `verify_code.py` + tests.

### Pattern C: Full-Site UI/UX Quality Sweep
- Subagent 1: Contrast & Accessibility (`antislop-human`)
- Subagent 2: Typography & Spacing Rhythm (`impeccable`)
- Subagent 3: Viewport & Mobile Breakpoints (`antislop-layoutmobile`)
- Coordinator synthesizes the multi-angle audit into an actionable punch list.
