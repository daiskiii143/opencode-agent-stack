---
name: anti-hallucination-gate
description: Enforce zero-tolerance anti-hallucination checks, preventing guessed outputs and validating Python and JavaScript syntax prior to completion.
---

# Anti-Hallucination Gate Protocol

Strictly enforce correctness and physical verification. Under no circumstance should tool outputs, test passes, or API responses be assumed or hallucinated.

## Core Directives

1. **Zero Guessing of Results**:
   - Never assume a command succeeded or tests passed without executing them and reading output.
   - Never invent mock results or fabricate API shapes.
2. **Mandatory Syntax Verification**:
   - Always run `verify_code.py` against all modified Python and JavaScript/TypeScript files before finishing any task.
   ```bash
   python3 skills/anti-hallucination-gate/scripts/verify_code.py <path-to-file1> <path-to-file2>
   ```
3. **Execution Over Assumption**:
   - If a script or installation step is created, physically execute it in the shell and inspect standard error and return codes.
