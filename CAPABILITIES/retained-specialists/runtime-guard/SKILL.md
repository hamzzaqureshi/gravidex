---
name: runtime-guard
description: "Runtime safety guardrails for AI coding agents adapted from gstack (careful, freeze, unfreeze, guard). Intercepts destructive shell commands before execution via PreToolUse hook (98.1% replay catch rate across 254,322 commands) and enforces fail-closed directory-scoped edit boundaries for file write/edit tools."
license: MIT
---

# Runtime Guard

Self-contained POSIX/Bash runtime safety hooks adapted from `garrytan/gstack` (`careful`, `freeze`, `unfreeze`, `guard`, MIT). Requires zero Bun or third-party dependencies: uses `bash`, standard POSIX utilities, and `python3` (with `node` fallback).

> **Note:** Static configuration audits live in `agentshield`. Use `runtime-guard` to intercept commands and edits **at tool-execution time**.

## Three Operational Modes

| Mode | Hook Script(s) | Polarity | Behavior |
|---|---|---|---|
| **Careful** | `scripts/check-careful.sh` | HIGH = `deny`, MEDIUM = `ask` | Warns or blocks destructive shell commands (`rm -rf`, `git push --force`, `DROP TABLE`, `kubectl delete`, etc.). Allows safe scratch cleanup. |
| **Freeze / Unfreeze** | `scripts/check-freeze.sh` + `scripts/freeze-state.sh` | Fail-closed `deny` | Blocks Edit/Write/NotebookEdit outside the pinned directory boundary until released. |
| **Guard** | Both hooks combined | Maximum safety | Destructive command checks plus directory edit boundary lock. |

## Quick Start: Manual Boundary Control

```bash
# Lock file edits to a single directory (set GSTACK_STATE_ROOT to isolate state)
./scripts/freeze-state.sh set /path/to/allowed/dir

# Release boundary lock
./scripts/freeze-state.sh clear
```

## Hook Integration (Claude Code / OpenCode / Antigravity)

Point `PreToolUse` hooks to the absolute path of this capability's `scripts/` directory (all scripts resolve sibling helpers relative to `BASH_SOURCE[0]`):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "bash \"<path-to-runtime-guard>/scripts/check-careful.sh\"" }]
      },
      {
        "matcher": "Edit|Write|NotebookEdit",
        "hooks": [{ "type": "command", "command": "bash \"<path-to-runtime-guard>/scripts/check-freeze.sh\"" }]
      }
    ]
  }
}
```

## Script Inventory (`scripts/`)

| Script | Role |
|---|---|
| `check-careful.sh` | PreToolUse destructive-command detector (Bash / PowerShell JSON stdin) |
| `check-freeze.sh` | PreToolUse fail-closed directory boundary checker (Edit / Write / NotebookEdit) |
| `freeze-state.sh` | Lock-safe boundary state writer (`acquire`, `set`, `release`, `clear`) |
| `hook-extract.sh` | Shared JSON field extractor and state-root wrapper |
| `mask-commit-message.awk` | Masks quoted commit messages so prose never triggers false positives |
| `gstack-state-root.sh` | Pure-bash state root resolver (`GSTACK_STATE_ROOT` -> `GSTACK_HOME` -> `~/.gstack`) |
| `gstack-lock.sh` | Race-safe `noclobber` directory lock helper |
| `gstack-slug` | Project slug resolver (only invoked when per-project pattern files exist) |

## Progressive Disclosure References

- [careful-patterns.md](references/careful-patterns.md): Complete table of guarded destructive command families and safe exceptions.
- [freeze-boundary.md](references/freeze-boundary.md): Freeze, unfreeze, and combined guard setup and edge-case rules.
