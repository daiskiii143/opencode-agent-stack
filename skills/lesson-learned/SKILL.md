---
name: lesson-learned
description: "Record a crisp, permanent 1-2 line rule into the project root GEMINI.md under 'Lessons Learned (Do Not Repeat)' after fixing a bug or correcting an agent mistake."
---

# Lesson Learned Protocol (`lesson-learned`)

Use this skill immediately after resolving a tricky bug, debugging a build or test failure, or correcting an AI hallucination/misstep. It guarantees the agent stack never repeats the same error in future sessions.

## Protocol

1. **Identify the Mistake**:
   - Pinpoint the exact root cause: wrong import path, forgotten build step, API contract mismatch, unhandled null case, invalid flag, or broken dependency.
2. **Formulate a Crisp Rule**:
   - Craft a concise 1-2 line imperative rule.
   - Example format:
     - `- [React 19 Hooks]: Do not use useFormState; migrate to useActionState in React 19 / Next.js 15.`
     - `- [Imports]: Always import paths using absolute alias '@/components/...' instead of deep relative '../../'.`
3. **Locate or Initialize `GEMINI.md`**:
   - Look for `GEMINI.md` in the current workspace root.
   - If missing, initialize it first with `project-brain-init` or create the minimal section:
     ```markdown
     # Project Context & Architecture Guide (GEMINI.md)

     ## Lessons Learned (Do Not Repeat)
     ```
4. **Append the Rule**:
   - Append the rule cleanly under `## Lessons Learned (Do Not Repeat)`.
   - Do not duplicate existing rules.
5. **Confirm to User**:
   - Inform the user in 1 sentence that the lesson was committed to the project brain.
