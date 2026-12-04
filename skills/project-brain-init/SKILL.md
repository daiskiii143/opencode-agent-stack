---
name: project-brain-init
description: "Initialize or refresh a persistent project memory file (GEMINI.md) in the workspace root by scanning manifests, file trees, commands, and design rules."
---

# Project Brain Initializer (`project-brain-init`)

Use this skill when onboarding into a new or existing repository that lacks a structured `GEMINI.md` file, or when a repository's stack or architecture has significantly evolved.

## Protocol

1. **Inspect Workspace Manifests**:
   - Scan for package definitions: `package.json`, `pnpm-workspace.yaml`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`, etc.
   - Scan for configuration files: `tsconfig.json`, `vite.config.*`, `next.config.*`, `Dockerfile`, `.env.example`.
   - Check if existing design documentation exists (e.g. `DESIGN.md`, `styleguide.md`).
2. **Identify Standard Commands**:
   - Extract install, build, test, and dev script commands directly from the manifests.
3. **Map High-Level Directory Layout**:
   - List the primary source roots (`src/`, `app/`, `lib/`, `pkg/`, `tests/`).
4. **Generate `GEMINI.md`**:
   - Read the template from `~/.gemini/config/templates/GEMINI.md` (or workspace `templates/GEMINI.md`).
   - Populate each section (`## Tech Stack`, `## Architecture & Key Paths`, `## Commands`, `## Design Rules`, `## Lessons Learned (Do Not Repeat)`).
   - Write the populated file directly to the workspace root as `GEMINI.md`.
5. **Verify**:
   - Ensure `GEMINI.md` is clean, concise, and contains zero speculative or hallucinated commands.
