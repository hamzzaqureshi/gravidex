> Source: `cursor/plugins@6e5454d` (`pstack/skills/figure-it-out/SKILL.md`, MIT)

# Figure It Out

Use when no narrower playbook fits: a large migration, an ambitious multi-part change, or unattended work a human will review after stepping away.

Before writing production code, deliver the workflow itself: a sequence of phases that scales rigor to risk, runs a hypothesis loop, and leaves an auditable decision trail.

## Phase A: Frame

Ground first, then commit. State these three items before starting execution:
- **Done predicate:** A falsifiable condition that proves completion on the real artifact (not a self-report).
- **Scope:** Quantified rough units, effort, and blockers discovered during grounding.
- **Rigor level:** Bias high. One-way doors and high blast-radius changes get stronger gates and artifacts. Reversible low-stakes steps get lighter checks. Rigor means concrete gates and artifacts, not "try harder".

Present the framing and tradeoffs. Reversible steps can proceed immediately; multi-hour or irreversible runs earn one explicit user checkpoint first.

## Phase B: Design the Workflow

Decompose into atomic, independently verifiable units ordered riskiest-unknown-first. Build scaffolding and verification before feature work:
- Build the verification harness first and capture the pre-change baseline so every check reads as `old value vs new value`.
- For one-way-door design decisions, write down competing shapes and compare tradeoffs (or run a parallel multi-model check). Skip heavy design exploration for settled mechanical work.
- Decide what runs in parallel. Parallelize only across clean seams with isolated worktrees or branches (see [using-git-worktrees.md](using-git-worktrees.md)).
- Write out the concrete phase list so the human can review it before execution starts.

## Phase C: Run the Loop

Treat each unit as one small experiment:
1. State the hypothesis.
2. Make the smallest change that tests it.
3. Verify against the predicate on the real artifact before moving to the next unit (do not batch checks at the end).
4. Keep the change if it advances the predicate; revert in full if it does not.

Verify by inspecting real artifacts, never a worker's self-report. When something passes too easily, suspect the observation method before trusting the system. If a delegated worker games a gate, reset and harden the contract. If a gate itself is flawed, fix the gate in its own separate change rather than routing around it.

Use explicit verdicts:
- `VERIFIED`: Proven on the real artifact against the predicate.
- `NOT VERIFIED`: Failed or untested.
- `INCONCLUSIVE`: Ambiguous result. Never treat inconclusive as a pass, and never hide a negative result.

## Phase D: Keep the Audit Trail

Record checkpoints, forks, reverts, and verification outcomes via [show-me-your-work.md](../techniques/show-me-your-work.md) and [decision-log.sh](../../scripts/decision-log.sh). Log each unit as it lands rather than reconstructing history at the end. For large or risky work, commit the TSV trail alongside the PR so reviewers can audit decisions next to the diff.

## Phase E: Verify and Hand Back

Check the complete system against the Phase A predicate on the real product, not just the harness. Encode any recurring correction or failure mode as a lint rule, script, check, or test so future runs cannot repeat it.

**Reply:** the designed playbook, rigor level and rationale, decision-trail path, what is `VERIFIED` against the predicate, and what remains open or `NOT VERIFIED` / `INCONCLUSIVE`.
