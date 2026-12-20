---
name: billion-context
description: >
  Universal context-compression and memory management proxy (bili).
  Use when sessions run long (thousands of turns or millions of tokens), when context windows are limited,
  or when cleaning up session storage, auditing prefix-cache hit rates, or compressing/decompressing conversation context.
allowed-tools:
  - Bash(bili *)
---

# billion-context (bili)

`billion-context` is a universal context-compression proxy for long-lived AI coding sessions. It compresses consumed conversation turns into layered, reversible summaries while keeping prompt cache prefixes intact (95-97% cache hit rate).

## Core Tools & Commands

When active, the proxy provides 4 context-management tools:

| Tool | Action |
|---|---|
| `compress` | Fold a message range into a detailed hierarchical summary |
| `decompress` | Restore a compressed range when exact original details are needed |
| `search_context` | Keyword search across compressed summaries and visible messages |
| `acp_status` | Context usage overview and compressible range availability |

## CLI Administration

### 1. Storage & Session Cleanup

```bash
# List all persisted sessions (id, size, last updated, active/archived)
bili sessions ls

# Identify foreign/drifted blocks in transcripts
bili sessions foreign-blocks

# Clean up sessions older than N days and vacuum database
bili storage gc --days 30 --vacuum full

# Dry-run storage cleanup plan
bili storage gc --dry-run

# Remove a specific dead session
bili sessions rm <session-id>
```

### 2. Cache & Health Audit

```bash
# Check cache hit rate and breakdown of misses
bili acp-cache diff <dump-dir>

# Run environment diagnostics and repair drifted ledgers
bili doctor --fix
```

### 3. Client Launches & Proxy Modes

- Start standalone background proxy on port 8787:
  ```bash
  bili start
  ```
- Launch client sessions through the proxy:
  ```bash
  bili antigravity
  bili claude
  bili opencode
  bili codex
  ```
- Install client native plugin:
  ```bash
  bili plugin install claude
  bili plugin install opencode
  bili plugin install codex
  ```

## Configuration

Configuration lives at `~/.config/billion-context/billion-context.json`.
Logs tee to `~/.local/state/billion-context/bili.log`.
