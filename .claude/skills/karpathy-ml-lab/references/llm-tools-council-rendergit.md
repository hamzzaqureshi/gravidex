# llm-council and rendergit Guide

Verified workflows from `karpathy/llm-council` and `karpathy/rendergit` (MIT).

## llm-council (Three-Stage Multi-LLM Consensus)

Local web app pattern querying multiple LLMs via OpenRouter (`OPENROUTER_API_KEY` in `.env`, never committed):

1. **Stage 1 — First Opinions:** Dispatch the prompt independently to all council models and collect raw answers.
2. **Stage 2 — Anonymized Peer Review:** Strip model identities before sending peer answers back to each model for accuracy and insight ranking. Never leak provider names in Stage 2 or models play favorites.
3. **Stage 3 — Chairman Synthesis:** Pass all Stage 1 answers plus Stage 2 rankings to one designated chairman model to compile the final response.

### Setup

```bash
# Backend
uv sync

# Frontend
cd frontend && npm install && cd ..
```

Note: In GraviDex, for code/architecture deliberation without spinning up the web app, use `autonomous-agent-engineering` (`court-deliberation.md` and `arena-tournament.md`).

## rendergit (Repository-to-Single-Page Flattener)

Flattens any git repository into one static HTML page with two views:
- **Human View:** Syntax-highlighted code, rendered markdown, sidebar navigation.
- **LLM View:** Raw CXML text ready to paste into long-context LLMs.

### Usage

```bash
# Install cleanly via uv tool
uv tool install git+https://github.com/karpathy/rendergit

# Render a repository
rendergit https://github.com/karpathy/nanochat
```

Use `rendergit` when onboarding onto an unfamiliar small/medium repository or preparing clean repository snapshots for review.
