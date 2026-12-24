# GraviDex Changelog

This file records all notable changes to GraviDex.
The format follows Keep a Changelog.

---

## [Unreleased]

### Added

- `steal`: restored the Steal Like an Artist capability (removed in the v3.0.0 cleanup). Shorter `SKILL.md`, a new principles reference from public summaries, and the original CLI and tests.

## [3.0.1] - 2026-12-21

### Added
- **Six `engineering-playbooks` modules:** `benchmark-checklist`, `show-me-your-work`, `why-and-how`, `reflect`, `reframe`, and `figure-it-out`. Sources are `cursor/plugins@6e5454d` and `PickleBoxer/pstack@01a3029`.
- **Two POSIX scripts:** `scripts/decision-log.sh` appends sanitized TSV decision rows. `scripts/worktree-audit.sh` audits linked worktrees without changing them.
- **Four new unit tests:** They cover provenance, both scripts, and dangling references.

### Changed
- Made `interrogate`, `hillclimb`, `blast-radius`, `perf-issue`, `bug-fix`, `babysit`, `session-pickup`, `pause-safely`, `trace-forensics`, and `runtime-forensics` self-contained. Removed Cursor-only model IDs, paths, and links to skills that GraviDex does not ship.
- Set `engineering-playbooks` provenance to version `1.2.0` with status `active`.

---

## [3.0.0] - 2026-12-20

### Added
- **7 Standardized Domains and 9 Installer Bundles:** Grouped all capabilities into `engineering`, `safety-qa`, `ml-research`, `automation`, `web-research`, `design`, and `docs-meta`, plus tier bundles `curated` and `specialists`.
- **11 Active Specialist Capabilities (21 to 32 Total):**
  - `agent-browser`: Native Rust CDP browser CLI with `@eN` refs, live streams, and Electron, Slack, and WebMCP modules.
  - `agent-desktop`: OS computer use via native accessibility trees (`AT-SPI`, `AX API`, `UI Automation`).
  - `billion-context`: Context compression proxy (`bili`) with reversible summaries and prefix-cache preservation.
  - `egm`: Google Elephant-Goldfish Model for drafting and stateless zero-context review swarms.
  - `engineering-playbooks`: Synthesized playbooks and review lenses from `cursor/plugins@6e5454d` (`pstack`, `cli-for-agent`, `continual-learning`), `garrytan/gstack@521e722`, `obra/superpowers@522986d`, and `ymcbzrgn/engineering-corpus@532c228`.
  - `firecrawl`: Clean markdown extraction, deep crawls, paper index, developer docs index, and US legal index.
  - `karpathy-ml-lab`: Operational guides and stdlib `results.tsv` ledger CLI for `autoresearch`, `nanochat`, `nanoGPT`, `llm.c`, `micrograd`, `llm-council`, and `rendergit`.
  - `logo-design`: Geometric SVG identity design with 1,400+ reference logos and audit scripts.
  - `playwright-cli`: Token-efficient Playwright CLI with test generation, traces, mocks, and screencast dashboard.
  - `real-engineering`: Composable engineering skills derived from `mattpocock/skills`.
  - `runtime-guard`: Self-contained POSIX/Bash `PreToolUse` hooks (`careful`, `freeze`, `unfreeze`, `guard`) adapted from `garrytan/gstack` with zero Bun dependency.
- **Prior-Art Citation and License Receipts:** Added commit-pinned citation rules and automated license-class receipts (`engineering-playbooks/references/techniques/prior-art-receipts.md`).
- **Gate Integrity and PR Receipts:** Added RH-1 to RH-4 anti-reward-hacking rules and commit-bound PR verification receipts to `quality-engineering`.

### Changed
- **Refreshed `real-engineering`:** Synced to `mattpocock/skills@6634aff` across all 39 skills (renamed `chief-of-staff` to `ea`, added `perfect-docs`, removed `setup-pre-commit`).
- **Registry v3.0.0:** Updated `CAPABILITIES/capability-registry.yaml` to version `3.0.0`. Marked all 32 entries `active`, standardized `domain:`, and fixed the truncated `agentshield` description.
- **Installers and Packager:** Updated `install.py`, `install.sh`, and `package.py` to version `3.0.0` across 32 capabilities and 9 bundles. Added `CHANGELOG.md`, `AGENTS.md`, and `scripts/` to release archives.
- **Synchronizer:** Added `--prune` to `scripts/sync-skills.py` to remove stale directories from workspace mirrors without changing unrelated global skills.
- **Mirror Parity Test:** Added a 10th test in `TESTS/capability-tests/test_capabilities.py` to check `.agents/skills`, `.claude/skills`, and `.opencode/skills` parity.
- **Documentation:** Rewrote `README.md`, `CONTRIBUTING.md`, `SHARING.md`, `SECURITY.md`, `AGENTS.md`, and this release entry in ASD-STE100 80% Pragmatic Mode. Reached 50/50 on the README scorecard. Added a Mermaid architecture diagram to `README.md`.
- **Verification Harness:** Expanded `test_all.py` from 31 to 41 parallel suites. Guarded optional host CLI checks in `firecrawl` and `billion-context` with `unittest.skipUnless` for clean CI runs.

### Removed
- Removed 18 obsolete legacy skill directories from `.claude/skills/` to match the 32 canonical capabilities.
- Removed the unreferenced root image `ASD-STE100.png`.
- Added `.tmp/` to `.gitignore` and removed local `.rigor/`, `QUARANTINE/`, `.tmp/`, `__pycache__/`, and `*.pyc` clutter.

---

## [2.2.0] - 2026-11-07

### Capabilities Expansion: Karpathy Guidelines & Stageshow Faux UI
- **Active Capabilities Suite (21 Active Capabilities):**
  - Expanded from 19 to 21 active capabilities (8 Curated Capability Packs + 13 Retained Independent Specialists).
  - Integrated 2 new Retained Specialists:
    - `karpathy-guidelines`: Behavioral guidelines derived from Andrej Karpathy's observations on LLM coding pitfalls. Enforces 4 core pillars: Think Before Coding, Simplicity First, Surgical Changes, and Goal-Driven Execution. Includes sanitized reference examples, Claude Code behavioral integration, and Cursor IDE rule definitions.
    - `stageshow`: Benji Taylor's faux product UI engine. Features deterministic React interaction choreography (`Act<S>` API), device geometry for macOS/iOS Dynamic Island/browsers, realistic cursor arcs, and automated contact-sheet frame verification scripts (`film.mjs`, `jumps.mjs`, `layout.mjs`).
- **Zero-Emoji Governance Enforcement:**
  - Sanitized all upstream emoji characters across code, fixtures, and documentation to strictly uphold the zero-emoji ban.
- **Unified Test Harness:**
  - Expanded from 29 to 31 parallel test suites with high-performance sandboxing (`test_karpathy_guidelines.py`, `test_stageshow.py`).
  - 100% test pass rate across all suites.
- **Installer & Registry Updates:**
  - Updated `install.py` and `install.sh` to support all 21 capabilities across interactive and automated modes.
  - Synchronized `CAPABILITIES/capability-registry.yaml`, `.agents/skills`, `.claude/skills`, and `.opencode/skills`.

---

## [2.1.0] - 2026-11-06

### Capabilities Expansion & Distribution Architecture
- **Active Capabilities Suite (19 Active Capabilities):**
  - Expanded from 13 to 19 active capabilities (8 Curated Capability Packs + 11 Retained Independent Specialists).
  - Integrated 6 new Retained Specialists:
    - `asd-ste100`: Simplified Technical English (Issue 9) & Karpathy 80% Pragmatic Mode, deterministic standard library linter (`ste_lint.py`), and offline dictionary lookup (`ste_lookup.py`).
    - `boardui`: React design system for agentic dashboards (69 source components, 400+ semantic tokens, RTL support).
    - `awwwards`: Award-caliber site builder, art direction, and WebGL animation engine.
    - `jury`: Objective blind-critic website scoring against Awwwards juror standards.
    - `motionsites-web-builder`: Cinematic motion recipes, media shelf, and Playwright screenshot QA loop.
    - `lemo-opuscar`: 67-style algorithmic film directing, Kokoro TTS voice, and procedural audio.
- **Unified Test Harness:**
  - Expanded to 29 parallel test suites with high-performance sandboxing.
  - Added public repository checkout resiliency for CI runners and clean installations.
- **Packaging & Documentation:**
  - Standardized release packaging via `package.py` producing `gravidex.zip` (6.89 MB), `gravidex.tar.gz` (6.36 MB), and Antigravity plugin drop-in `gravidex-pack/`.
  - Achieved 50/50 on the Writing README Quality Scorecard and 100/100 on the Humanizer Prose Audit.
  - Verified 100% passing GitHub Actions CI across Python 3.10, 3.11, 3.12, and 3.13.

---

## [2.0.0] - 2026-11-05

### Capability Consolidation & Source Preservation Architecture
- **Two-Layer Architecture:** Migrated GraviDex from an uncurated collection of 48 individual skills into a two-layer capability library:
  - **Layer A (Source Library - `SOURCES/`):** Full, immutable upstream source archive for 48 original skills across 6 upstream repositories. Covers `hamzzaqureshi-gravidex`, `affaan-m-ecc`, `heydamir-unslop`, `dickwu-apple-design`, `affaan-m-agentshield`, and `tripleyak-skillforge` with `source-index.yaml` and `license-register.yaml`.
  - **Layer B (Curated Capability Library - `CAPABILITIES/`):** 13 active capabilities (8 curated packs and 5 specialists). Exposed to Antigravity IDE, OpenCode, and Claude Code.
- **Cognitive & Token Footprint Reduction:**
  - Active runtime entry points reduced from 48 down to 13 (-73%).
  - Discovery `SKILL.md` word count reduced from 90,714 words down to ~14,200 words (-84%).
  - Deployed directory footprint reduced from 169 down to 39 directories (-77%).
- **Curated Capability Packs (`CAPABILITIES/curated/`):**
  - `autonomous-agent-engineering`: Ponytail minimal diffs, Socratic interrogation, Court, Arena, Model Router, Impeccable lifecycle, ECC memory vault.
  - `backend-engineering`: API design, backend patterns, error handling, MCP server patterns.
  - `design-systems`: TypeUI 67 themes, Sanzo Wada color matrix, logo design identity, editorial diagram design.
  - `frontend-engineering`: Frontend React/Next.js patterns, Three.js WebGL scenes, browser QA verification.
  - `interface-design`: Apple HIG design, UI/UX Pro Max guidelines, anti-slop redline pass, taste motion calibration.
  - `quality-engineering`: Test-driven development, empirical verification (Rigor), E2E testing, evaluation harness.
  - `security-audit`: Coverage-led vulnerability hunting, OWASP Top 10 detection, security review.
  - `technical-documentation`: README-driven development, Architectural Decision Records (ADRs), codebase onboarding, git workflow.
- **Retained Independent Specialists (`CAPABILITIES/retained-specialists/`):**
  - `agentshield`: Hardened agent harness and configuration auditor.
  - `last30days`: Real-time cross-platform social intelligence engine.
  - `rev-engineer`: Reverse engineering and binary deconstruction tools.
  - `scrapling`: Adaptive web scraping, stealth browsing, and anti-bot bypass.
  - `skillforge`: AI agent skill lifecycle management and governance.
- **Operational Automation & Lifecycle Tools:**
  - `scripts/rebuild-capabilities.py`: Automated three-way rebuild and upstream drift analysis engine.
  - `scripts/consolidate.py`: Interactive and scripted engine for consolidating future skills into capability packs.
  - `scripts/validate.py`: Upgraded to support `--capabilities` and `--all-scopes`.
  - `scripts/rollback.sh`: Added instant non-destructive rollback capability.
  - `test_all.py`: Expanded to 26 suites, integrating capability verification, governance rules, and isolated sandboxes.
- **Governance & Policy Artifacts:**
  - Established `GRAVIDEX.md`, `AGENTS.md`, `SHARING.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `CHANGELOG.md`.
  - Enforced strict zero-emoji compliance and supply-chain safety across all files.
