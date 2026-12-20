---
name: engineering-playbooks
description: "Operational engineering playbooks and review lenses synthesized from pstack (Cursor), cli-for-agent, continual-learning, and gstack. Covers metric-driven hillclimbing, runtime and trace forensics, blast-radius proof, statechart verification, stacked PR babysitting and bottom-up shipping, session handoff, gate integrity checks, and specialist diff review."
license: MIT
---

# Engineering Playbooks

Synthesized operational playbooks, verification techniques, and diff-review lenses combining three complementary lineages:
- **Cursor `pstack` (Lauren Tan):** Task playbooks, `blast-radius` runtime proof, `interrogate`, `statechart`, and verification skill authoring.
- **Cursor `cli-for-agent` & `continual-learning`:** Reliable agent-facing CLI design and high-signal `AGENTS.md` updates.
- **Garry Tan's `gstack`:** Pre-landing diff classification, Gate Integrity (RH-1..RH-N anti-reward-hacking catalog), and specialist review lenses.
- **Jesse Vincent's `obra/superpowers`:** Subagent-driven execution ("rulings, not stalls"), anti-sycophancy review reception, isolated git worktree detection, and safe branch cleanup.
- **`ymcbzrgn/engineering-corpus`:** Commit-pinned prior-art citation and license-class receipt protocol.

Duplicate disciplines already covered by GraviDex (`tdd`, `arena`, `architect`, `technical-writing`, `unslop`, `browse`, `qa`) are intentionally omitted. Load only the playbook matching the active task.

## Non-Negotiable Rules

1. **Name the data shape first.** Before editing logic across function boundaries, state the input/output types and invariants.
2. **Prove safety by running code.** A persuasive blast-radius writeup is worthless on its own. Write and run a check that fails loud if the safety assumption breaks.
3. **One change, one measurement.** In `hillclimb` and `perf-issue`, never stack untested changes. Accept only wins past noise with regression gates green; revert failures in full.
4. **Never silence a failing gate.** Do not delete, skip, or relax a test or lint rule to turn red green, and do not present a mock/static read as runtime proof.
5. **Keep changes scoped and verifiable.** Stage only changed files, verify each unit independently, and keep `decision.tsv` logs untracked.
6. **Rulings, not stalls.** During autonomous plan execution, resolve minor ambiguities and record each choice as `Ruling: <decision> — <why> — <cost if wrong>` instead of stalling.
7. **Never delete uncommitted or untracked files.** During branch or worktree cleanup, leave any file listed by `git status --porcelain` intact unless the user explicitly approves deleting those specific files.

## Task Router

### Operational Playbooks (`references/playbooks/`)

| Task / Trigger | Playbook | Primary Outcome |
|---|---|---|
| Sustained metric improvement against a target | [hillclimb.md](references/playbooks/hillclimb.md) | Frozen harness, `decision.tsv`, one commit per kept win |
| Live memory leak, idle-CPU spin, or glitch | [runtime-forensics.md](references/playbooks/runtime-forensics.md) | Root cause isolated via live instrumentation |
| Captured cpuprofile, trace, spindump, or heap snapshot | [trace-forensics.md](references/playbooks/trace-forensics.md) | Bottleneck proven from profiling artifact |
| Measured slowness (one-off fix) | [perf-issue.md](references/playbooks/perf-issue.md) | Baseline-to-after delta with verified improvement |
| Reproducible defect requiring runtime proof | [bug-fix.md](references/playbooks/bug-fix.md) | Minimal repro, root cause fix, regression test |
| Drive a PR or stack through CI, conflicts, and reviews | [babysit.md](references/playbooks/babysit.md) | Merge-ready stack with threads resolved |
| Independently verify and land a green stack | [shipping.md](references/playbooks/shipping.md) | Contiguous verified run landed bottom-up |
| Resume or take over prior agent work | [session-pickup.md](references/playbooks/session-pickup.md) | Verified state snapshot before continuing |
| Suspend in-flight work cleanly | [pause-safely.md](references/playbooks/pause-safely.md) | Clean handoff notes and untouched worktree |
| Open a review-ready PR from ordered commits | [opening-a-pr.md](references/playbooks/opening-a-pr.md) | Conventional title, briefing body, check evidence |
| Large migration or multi-part work with no matching playbook | [figure-it-out.md](references/playbooks/figure-it-out.md) | Designed phase list, hypothesis loop, decision trail |
| Execute plan tasks with isolated fresh subagents | [subagent-driven-development.md](references/playbooks/subagent-driven-development.md) | Per-task spec/quality review + ruling ledger |
| Create or detect an isolated git worktree | [using-git-worktrees.md](references/playbooks/using-git-worktrees.md) | Native-first isolation check + worktree fallback |
| Integrate and finish a completed branch safely | [finishing-a-development-branch.md](references/playbooks/finishing-a-development-branch.md) | Verified tests, option prompt, zero accidental deletes |

### Techniques (`references/techniques/`)

| Technique | File | When to Load |
|---|---|---|
| Blast Radius Proof | [blast-radius.md](references/techniques/blast-radius.md) | Small or risky diffs where grep misses hidden breakage |
| Contested Design Interrogation | [interrogate.md](references/techniques/interrogate.md) | High-stakes PRs or architectural designs under debate |
| Statechart (TLA+ / Lean 4) | [statechart.md](references/techniques/statechart.md) | Concurrency protocols, state machines, formal proofs |
| Verification Skill Authoring | [verification-authoring.md](references/techniques/verification-authoring.md) | Creating runtime or formal verification skills for a repo |
| CLI for Agents | [cli-for-agent.md](references/techniques/cli-for-agent.md) | Designing CLIs that coding agents invoke reliably |
| Continual Learning | [continual-learning.md](references/techniques/continual-learning.md) | Distilling recurring corrections into concise `AGENTS.md` rules |
| Prior-Art Receipts | [prior-art-receipts.md](references/techniques/prior-art-receipts.md) | Commit-pinned citations and license-class receipts for external repos |
| Benchmark Checklist | [benchmark-checklist.md](references/techniques/benchmark-checklist.md) | Vetting any performance number before reporting it |
| Show Me Your Work | [show-me-your-work.md](references/techniques/show-me-your-work.md) | Append-only decision trail for long or unattended runs |
| Why and How | [why-and-how.md](references/techniques/why-and-how.md) | Runtime mental model (how) and cited design intent (why) |
| Reflect | [reflect.md](references/techniques/reflect.md) | Turning session lessons into approved skill edits |
| Reframe | [reframe.md](references/techniques/reframe.md) | Learning expert vocabulary for what you are building |

### Review & Gate Integrity (`references/review/`)

| Reference | File | When to Load |
|---|---|---|
| Pre-Landing Checklist | [pre-landing-checklist.md](references/review/pre-landing-checklist.md) | PR type classification and blocking-vs-minor diff review |
| Gate Integrity Catalog | [gate-integrity.md](references/review/gate-integrity.md) | Auditing test/CI/config hunks for reward hacking (RH-1..RH-N) |
| Specialist Review Lenses | [specialist-lenses.md](references/review/specialist-lenses.md) | Targeted checks: API contract, migration, reliability, state machines, security, perf |
| Receiving Code Review | [receiving-code-review.md](references/review/receiving-code-review.md) | Verify reviewer claims against code before editing; push back on errors |

### Scripts (`scripts/`)

| Script | Usage | Purpose |
|---|---|---|
| [decision-log.sh](scripts/decision-log.sh) | `decision-log.sh <logfile> <phase> <decision> <why> <evidence> <result>` | Append a sanitized TSV decision row |
| [worktree-audit.sh](scripts/worktree-audit.sh) | `worktree-audit.sh [-b <base-ref>] [repo-path]` | Read-only audit of linked worktrees before cleanup |

## Companion GraviDex Capabilities

- Use `real-engineering` for design-tree grilling (`/grill-me`), deep module architecture, and tracer-bullet specs.
- Use `runtime-guard` for shell destructive-command checks and directory edit locks.
- Use `quality-engineering` for TDD cycles, E2E suites, and commit-bound PR verification receipts.
- Use `karpathy-ml-lab` when the `hillclimb` target is an ML training run (`val_bpb`, fixed time budget).
