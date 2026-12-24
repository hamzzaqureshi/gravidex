# GraviDex

[![Release](https://img.shields.io/badge/release-v3.0.0-blue.svg)](./CHANGELOG.md)
[![Capabilities](https://img.shields.io/badge/capabilities-33%20active-success.svg)](./CAPABILITIES/capability-registry.yaml)
[![Tests](https://img.shields.io/badge/tests-42%2F42%20passed%20(100%25)-brightgreen.svg)](./test_all.py)
[![Dependencies](https://img.shields.io/badge/dependencies-zero%20(stdlib)-success.svg)](#system-requirements)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Platform](https://img.shields.io/badge/platform-Antigravity%20%7C%20OpenCode%20%7C%20Claude%20Code-purple.svg)](#quickstart-and-usage)

> A modular capability library for Google Antigravity IDE, OpenCode, and Claude Code. All core scripts use the Python standard library and POSIX shell with zero runtime dependencies.

[CAPABILITIES](./CAPABILITIES/capability-registry.yaml) | [INSTALLATION](#quickstart-and-usage) | [SHARING](./SHARING.md) | [CONTRIBUTING](./CONTRIBUTING.md) | [SECURITY](./SECURITY.md) | [CHANGELOG](./CHANGELOG.md) | [LICENSE](./LICENSE)

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Capabilities (33 Active, 7 Domains)](#capabilities-33-active-7-domains)
- [System Requirements](#system-requirements)
- [Quickstart and Usage](#quickstart-and-usage)
- [Packaging and Sharing](#packaging-and-sharing)
- [Verification Harness](#verification-harness)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

AI coding agents fail in four common ways. They report done before they run tests. They fill context windows with duplicate skills. They ignore repository conventions. They run destructive shell commands or delete failing tests.

GraviDex helps developers, engineering teams, and AI agent operators solve these failures. It provides **33 modular capabilities** across **7 domains**. The library contains 8 curated domain packs and 25 focused specialist tools.

Each capability uses progressive disclosure. The agent reads a short `SKILL.md` file first. It loads reference guides and scripts only when the task needs them.

Key upstream sources synthesized into GraviDex:

- `cursor/plugins` (`pstack`, `cli-for-agent`, `continual-learning`) adds hillclimbing, runtime forensics, trace forensics, blast-radius proofs, statecharts, and agent CLI design.
- `garrytan/gstack` adds POSIX `PreToolUse` runtime guards (`careful`, `freeze`, `unfreeze`, `guard`), Gate Integrity rules, PR receipts, and review lenses.
- `obra/superpowers` adds subagent execution with a ruling ledger, anti-sycophancy review reception, git worktree detection, and safe branch cleanup.
- `ymcbzrgn/engineering-corpus` adds commit-pinned prior-art citations and automated license-class receipts.
- `mattpocock/skills` refreshes `real-engineering` to commit `6634aff` across 39 composable skills.
- `karpathy/*` adds `karpathy-ml-lab` for `autoresearch`, `nanochat`, `nanoGPT`, `llm.c`, `micrograd`, `llm-council`, and `rendergit`.

---

## Architecture

```mermaid
flowchart TD
    A["User Prompt"] --> B["Agent Harness (Antigravity / Claude / OpenCode)"]
    B --> C["CAPABILITIES/capability-registry.yaml (33 Active)"]
    C --> D["Curated Packs (8)"]
    C --> E["Retained Specialists (25)"]
    D --> F["Compact SKILL.md Entrypoint"]
    E --> F
    F --> G["references/ (Load on Demand)"]
    F --> H["scripts/ (Zero-Dep Stdlib / POSIX)"]
    H --> I["test_all.py (42 Parallel Suites)"]
```

### Directory Structure

```text
gravidex/
├── CAPABILITIES/
│   ├── capability-registry.yaml              # Central registry (33 capabilities, 7 domains)
│   ├── curated/                              # 8 consolidated domain packs
│   │   ├── autonomous-agent-engineering/
│   │   ├── backend-engineering/
│   │   ├── design-systems/
│   │   ├── frontend-engineering/
│   │   ├── interface-design/
│   │   ├── quality-engineering/
│   │   ├── security-audit/
│   │   └── technical-documentation/
│   └── retained-specialists/                 # 25 focused specialist tools
│       ├── agent-browser/
│       ├── agent-desktop/
│       ├── agentshield/
│       ├── asd-ste100/
│       ├── awwwards/
│       ├── billion-context/
│       ├── boardui/
│       ├── egm/
│       ├── engineering-playbooks/
│       ├── firecrawl/
│       ├── jury/
│       ├── karpathy-guidelines/
│       ├── steal/
│       ├── karpathy-ml-lab/
│       ├── last30days/
│       ├── lemo-opuscar/
│       ├── logo-design/
│       ├── motionsites-web-builder/
│       ├── playwright-cli/
│       ├── real-engineering/
│       ├── rev-engineer/
│       ├── runtime-guard/
│       ├── scrapling/
│       ├── skillforge/
│       └── stageshow/
├── .agents/skills/                           # Antigravity workspace mirror
├── .claude/skills/                           # Claude Code workspace mirror
├── .opencode/skills/                         # OpenCode workspace mirror
├── install.sh                                # POSIX shell installer (9 bundles)
├── install.py                                # Python stdlib installer (9 bundles)
├── package.py                                # Release archive builder
└── test_all.py                               # 42-suite parallel test runner
```

---

## Capabilities (33 Active, 7 Domains)

### 1. Core Engineering and Architecture (`--bundle engineering`)

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`autonomous-agent-engineering`** | Curated Pack | Minimal diffs (Ponytail), 14-domain checks (Socratic), Court/Arena debates, Model Router failover, memory vault, and context compaction. |
| **`backend-engineering`** | Curated Pack | REST API design, Express/Next.js routes, typed error boundaries (TS/Python/Go), and MCP server architecture. |
| **`frontend-engineering`** | Curated Pack | React/Next.js architecture, state management, render tuning, Three.js WebGL, and Playwright UI checks. |
| **`billion-context`** | Specialist | Context compression proxy (`bili`). Builds reversible summaries and keeps 95-97% prefix-cache hit rates. |
| **`egm`** | Specialist | Google Elephant-Goldfish Model. Separates long-context drafting from stateless zero-context review swarms. |
| **`engineering-playbooks`** | Specialist | Operational playbooks and review lenses from `pstack`, `gstack`, `obra/superpowers`, and `engineering-corpus`. Covers hillclimb, forensics, blast-radius proof, statecharts, subagent runs, git worktrees, review reception, gate integrity, and prior-art receipts. |
| **`steal`** | Specialist | Steal Like an Artist method: swipe file, influence family tree, remix with credit, and subtraction. |
| **`karpathy-guidelines`** | Specialist | Four LLM coding rules: Think Before Coding, Simplicity First, Surgical Changes, and Goal-Driven Execution. |
| **`real-engineering`** | Specialist | Matt Pocock's 39 skills (`6634aff`): `grill-me`, `grill-with-docs`, deep modules, `GLOSSARY.md` and ADRs, tracer-bullet tickets, `wayfinder`, `perfect-docs`, `ea`, and TDD bug diagnosis. |

### 2. Quality, Verification and Safety (`--bundle safety-qa`)

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`quality-engineering`** | Curated Pack | TDD (80%+ coverage), Playwright E2E, eval harnesses, Rigor gates, Gate Integrity (RH-1 to RH-4), and commit-bound PR receipts. |
| **`security-audit`** | Curated Pack | OWASP Top 10 checks, coverage ledgers, AST analysis, and secure code-review workflows. |
| **`agentshield`** | Specialist | Static auditor for agent configs (`.claude/`, `.agents/`, `.opencode/`). Finds secrets, wildcard rules, hook flaws, MCP CVEs, and prompt injection. |
| **`rev-engineer`** | Specialist | Reverse engineering router for native, managed, Electron/JS, firmware, and browser targets. |
| **`runtime-guard`** | Specialist | Self-contained POSIX/Bash `PreToolUse` hooks from `gstack`. Blocks or warns on destructive commands and locks edits to one directory. Needs no Bun. |

### 3. ML and Autonomous Research (`--bundle ml-research`)

This bundle installs `karpathy-ml-lab`, `karpathy-guidelines`, and `engineering-playbooks`.

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`karpathy-ml-lab`** | Specialist | Guides and stdlib `results.tsv` ledger CLI for `autoresearch`, `nanochat`, `nanoGPT`, `llm.c`, `micrograd`, `llm-council`, and `rendergit`. Enforces fixed budgets, frozen evals, simplicity rules, and C/CUDA parity checks. |

### 4. Computer Use and Browser Automation (`--bundle automation`)

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`agent-browser`** | Specialist | Native Rust CLI for Chrome/Chromium over CDP. Uses `@eN` refs, session isolation, live streams, and Electron/Slack/WebMCP modules. |
| **`agent-desktop`** | Specialist | OS computer use through accessibility trees (`AT-SPI`, `AX API`, `UI Automation`). Runs headless ref actions with MCP and C ABI support. |
| **`playwright-cli`** | Specialist | Token-efficient Playwright CLI. Supports ref actions, test generation, traces, network mocks, video capture, and a live screencast dashboard. |

### 5. Web Research and Extraction (`--bundle web-research`)

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`firecrawl`** | Specialist | Clean markdown extraction, deep crawls, paper index, developer docs index, US legal index, and Alexandria workflows. |
| **`last30days`** | Specialist | Recent cross-platform consensus across Reddit, X, YouTube, TikTok, Hacker News, Polymarket, GitHub, and the web. |
| **`scrapling`** | Specialist | Adaptive web scraper and stealth crawler with HTTP/3, TLS impersonation, Cloudflare bypass, and RAG markdown output. |

### 6. Design and Creative Systems (`--bundle design`)

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`design-systems`** | Curated Pack | TypeUI 67 themes, Sanzo Wada 348 palettes, SVG brand marks, and 45 editorial diagram types. |
| **`interface-design`** | Curated Pack | Apple HIG, 22-framework UI/UX rules, 9-pass anti-slop redlines, Swiss typography, and motion tuning. |
| **`awwwards`** | Specialist | Builds award-grade sites from short prompts with art direction, WebGL (OGL), transitions, and browser QA. |
| **`boardui`** | Specialist | React design system for agent apps: 69 components, 400+ tokens, React Aria, Tailwind CSS v4, and RTL support. |
| **`jury`** | Specialist | Scores sites with a blind critic and automated checks (LCP, CLS, FPS, axe, hover state, SEO). |
| **`lemo-opuscar`** | Specialist | Produces short code-rendered films in 67 Canvas/WebGL styles with Kokoro TTS and procedural audio. |
| **`logo-design`** | Specialist | Designs geometric SVG marks with 1,400+ reference logos, optical audits, and export tools. |
| **`motionsites-web-builder`** | Specialist | Builds cinematic landing pages with 40 prompt examples, media shelf, 55+ motion recipes, and Playwright QA. |
| **`stageshow`** | Specialist | Builds faux product UI demos with React chrome, cursor arcs, device frames, and contact-sheet checks. |

### 7. Documentation, Language and Meta-Skills (`--bundle docs-meta`)

| Capability ID | Tier | Scope |
| :--- | :---: | :--- |
| **`technical-documentation`** | Curated Pack | README 50-point rubric, ADRs, onboarding maps, Humanizer prose polish, and Git commit workflows. |
| **`asd-ste100`** | Specialist | Simplified Technical English (Issue 9) and Karpathy 80% Mode with a stdlib linter and 4 cognitive modalities. |
| **`skillforge`** | Specialist | Creates, tests, checks, packages, and audits agent skills. Detects duplicates and trigger collisions. |

---

## System Requirements

| Tool | Minimum Version | Requirement | Purpose |
| :--- | :--- | :--- | :--- |
| **Python** | 3.10+ | Required | Runs linters, validators, ledger CLIs, packager, and `test_all.py`. |
| **Bash** | 4.0+ | Recommended | Runs `install.sh` and `runtime-guard` hooks. |
| **Node.js** | 18+ | Optional | Needed only for AST validators or external CLI tools. |

---

## Quickstart and Usage

### Example Workflow

Run a quick check, install a domain bundle, and execute a bundled CLI tool:

```bash
./install.sh --bundle engineering --global
./install.sh --bundle safety-qa --global
python3 -B CAPABILITIES/retained-specialists/karpathy-ml-lab/scripts/experiment_ledger.py init results.tsv
```

### Interactive Setup

Run the guided installer on your platform:

```bash
# Linux or macOS
./install.sh

# Windows, Linux, or macOS
python3 install.py
```

### Install by Domain Bundle

Choose only the domain bundle your project needs:

```bash
./install.sh --bundle engineering --global
./install.sh --bundle safety-qa --global
./install.sh --bundle ml-research --global
./install.sh --bundle automation --global
./install.sh --bundle web-research --global
./install.sh --bundle design --global
./install.sh --bundle docs-meta --global
```

Use `--bundle curated` for the 8 domain packs or `--bundle specialists` for the 25 specialist tools. Run `--list` to view all 33 names.

### Install All 33 Capabilities by Harness

```bash
# Antigravity IDE (global or project)
./install.sh --all --global
./install.sh --all --project

# Claude Code CLI (global or project)
./install.sh --all --claude
./install.sh --all --claude-project

# OpenCode CLI (global or project)
./install.sh --all --opencode
./install.sh --all --opencode-project
```

---

## Packaging and Sharing

Run the packager to generate clean release archives under `dist/`:

```bash
python3 -B package.py
```

The command creates four outputs:

- `dist/gravidex.zip`: Universal ZIP archive of all 33 capabilities and installers.
- `dist/gravidex.tar.gz`: Standard gzip tarball.
- `dist/gravidex-pack/`: Antigravity plugin folder for `~/.gemini/config/plugins/`.
- `dist/checksums.sha256`: SHA-256 verification hashes.

Read [SHARING.md](./SHARING.md) for distribution options.

---

## Verification Harness

Run all 42 parallel unittest and validation suites across isolated sandboxes:

```bash
python3 -B test_all.py
```

Set `TMPDIR=/home/hamza/.tmp` if host `/tmp` is full. On CI runners without optional host binaries, `firecrawl` and `bili` CLI checks skip cleanly.

```text
========================================================================
          GRAVIDEX CAPABILITY & SKILLS SUITE - TEST RUNNER
========================================================================
Mode: High-Performance Parallel (42 suites across isolated sandboxes)

  [gravidex-capabilities   ] PASS (Layer B Curated & Retained Capability Verification (10 tests))
  [gravidex-governance     ] PASS (Governance, Identity & Zero-Emoji Verification (8 tests))
  [capability-validator    ] PASS (Deterministic Structural & Frontmatter Validator)
  [engineering-playbooks   ] PASS (Engineering Playbooks, Forensics, Blast-Radius & Review Lenses)
  [runtime-guard           ] PASS (Runtime Guard Destructive Command & Directory Freeze Hooks)
  [karpathy-ml-lab         ] PASS (Karpathy ML Lab & Autoresearch Experiment Ledger CLI)
  ...
  [playwright-cli          ] PASS (playwright-cli Browser Automation, Test Generation & Screencast Engine)

========================================================================
Result: ALL PASS (100%)
========================================================================
```

---

## Contributing

Follow four rules for every contribution:

1. Use the Python standard library and POSIX shell with zero runtime dependencies.
2. Do not add emoji characters to code, tests, docs, or commit messages.
3. Keep zero broken relative links and zero pipe-to-shell install commands.
4. Check that `python3 -B scripts/validate.py --capabilities` and `python3 -B test_all.py` pass 100%.

Read [CONTRIBUTING.md](./CONTRIBUTING.md) before you open a pull request.

---

## License

GraviDex uses the [MIT License](./LICENSE).
