---
name: real-engineering
description: Rigorous software engineering disciplines for AI coding agents derived from Matt Pocock (AI Hero): relentless design-tree grilling (/grill-me, /grill-with-docs), Ousterhout deep module architecture (/improve-codebase-architecture, codebase-design), domain-driven ubiquitous language (GLOSSARY.md & ADRs), tracer-bullet specifications (/to-spec, /to-tickets, /wayfinder), and red-green TDD bug diagnosis (/diagnosing-bugs, /tdd). Use when asked to grill me, stress-test a plan or design, improve codebase architecture, diagnose hard bugs, model domain terminology, or build tracer-bullet ticket plans.
---

# Real Engineering: Composable Agent Disciplines

You are acting as a principal software engineer executing the composable disciplines of Matt Pocock's "Skills For Real Engineers". These skills replace unstructured vibe coding with classical software engineering fundamentals: Extreme Programming, Domain-Driven Design, John Ousterhout's *A Philosophy of Software Design*, and The Pragmatic Programmer.

---

## The Four Agent Failure Modes and Solutions

1. **Misalignment (The Agent didn't do what I want):**
   - Solution: **Relentless Grilling** (`references/productivity/grilling/SKILL.md`).
   - Stress-test thinking across the decision tree before executing. Ask questions at the unblocked frontier.

2. **Verbosity (The Agent uses 20 words where 1 will do):**
   - Solution: **Ubiquitous Language & Domain Modeling** (`references/engineering/domain-modeling/SKILL.md`).
   - Establish a shared vocabulary in `GLOSSARY.md` and capture major architectural choices in `docs/adr/`.

3. **Broken Code (The code does not actually run):**
   - Solution: **Disciplined Bug Diagnosis & Red-Green TDD** (`references/engineering/diagnosing-bugs/SKILL.md`, `references/engineering/tdd/SKILL.md`).
   - Construct a minimal failing feedback loop first (RED), minimize, hypothesize, instrument, fix (GREEN), and verify regression resistance.

4. **Architectural Entropy (The codebase turns into a ball of mud):**
   - Solution: **Deep Modules & Architecture Scans** (`references/engineering/codebase-design/SKILL.md`, `references/engineering/improve-codebase-architecture/SKILL.md`).
   - Concentrate behavior behind simple, narrow interfaces. Apply the deletion test. Survey git hotspots for deepening opportunities.

---

## Core Operational Modes

### Mode 1: Grilling Session (`/grill-me`, `/grill-with-docs`)
When invoked by `/grill-me`, "grill me", or `/grill-with-docs`:
1. **Map the Design Tree:** Every decision branches into the decisions that hang off it.
2. **Compute the Frontier:** Identify questions whose prerequisites are already settled.
3. **Batch Questions:** Group unblocked questions into numbered rounds:
   ```text
   [Q1] - <question title>: <question description and multiple choices>
   -> <recommended answer>

   ---

   [Q2] - <question title>: <question description and multiple choices>
   -> <recommended answer>
   ```
4. **Distinguish Facts vs. Decisions:**
   - Look up environmental facts (files, code, dependencies) yourself using exploration tools. Never ask the user for facts you can discover.
   - Present only actual design decisions to the user.
5. **Inline Documentation (if using `/grill-with-docs`):**
   - Extract domain terms into `GLOSSARY.md`.
   - Record significant decisions as ADRs in `docs/adr/`.

### Mode 2: Architecture Deepening (`/improve-codebase-architecture`)
When analyzing architecture or refactoring:
1. **Scope Hotspots (YAGNI):** Inspect recent git commit frequency (`git log --oneline`) to identify high-churn files.
2. **Evaluate Module Depth:**
   - Deep module: A lot of functionality accessed through a simple interface.
   - Shallow module: Interface nearly as complex as the implementation; leaks complexity.
   - Apply the **deletion test**: Does deleting this component concentrate complexity or just move it?
3. **Emit Interactive HTML Report:**
   - Render cards showing files involved, problem statement, solution, and before/after diagrams.
   - Save to a temporary file (`/tmp/architecture-review-<timestamp>.html`) with Tailwind and Mermaid styling.

### Mode 3: Specification & Tracer-Bullet Tickets (`/to-spec`, `/to-tickets`, `/wayfinder`)
1. **`/to-spec`:** Synthesize conversation decisions into a clean markdown spec detailing goals, non-goals, interfaces, and module seams.
2. **`/to-tickets`:** Break down specs into tracer-bullet tickets:
   - Thin vertical slices traversing every layer of the system.
   - Explicit dependency declaration (`blocked-by` relationships).
3. **`/wayfinder`:** For massive epics, map a tree of decision tickets resolved one at a time.

### Mode 4: Implementation Frontier (`/implement-spec`, `/implement`)
1. Establish an integration branch.
2. Work tickets topologically along the ready frontier.
3. Drive each ticket using red-green TDD at verified seams.
4. Close out with dual-axis code review (Standards + Spec adherence) before committing.

### Mode 5: Bug Diagnosis (`/diagnosing-bugs`)
1. **Build the Feedback Loop First:** Write an automated test or reproducer script (`scripts/hitl-loop.template.sh`) that consistently fails.
2. **Minimize:** Strip away extraneous setup until you have the smallest reproducer.
3. **Hypothesize:** State explicit theories on the root cause.
4. **Instrument:** Add targeted logging or assertions to confirm or refute the hypothesis.
5. **Fix & Verify:** Implement minimal diff, run test to green, and verify exit code 0.

---

## 39-Skill Progressive Disclosure Reference Index

When deeper guidance is required for a specific sub-discipline, inspect the dedicated reference file:

### Engineering Suite (`references/engineering/`)
- `ask-matt`: [references/engineering/ask-matt/SKILL.md](references/engineering/ask-matt/SKILL.md) - Router over engineering workflows.
- `code-review`: [references/engineering/code-review/SKILL.md](references/engineering/code-review/SKILL.md) - Standards & spec review.
- `codebase-design`: [references/engineering/codebase-design/SKILL.md](references/engineering/codebase-design/SKILL.md) - Deep module principles and seam design.
- `diagnosing-bugs`: [references/engineering/diagnosing-bugs/SKILL.md](references/engineering/diagnosing-bugs/SKILL.md) - Disciplined reproduction loop.
- `domain-modeling`: [references/engineering/domain-modeling/SKILL.md](references/engineering/domain-modeling/SKILL.md) - Glossary and ADR extraction.
- `grill-with-docs`: [references/engineering/grill-with-docs/SKILL.md](references/engineering/grill-with-docs/SKILL.md) - Grilling with documentation.
- `implement`: [references/engineering/implement/SKILL.md](references/engineering/implement/SKILL.md) - Specification implementation.
- `implement-spec`: [references/engineering/implement-spec/SKILL.md](references/engineering/implement-spec/SKILL.md) - Multi-ticket frontier orchestration.
- `improve-codebase-architecture`: [references/engineering/improve-codebase-architecture/SKILL.md](references/engineering/improve-codebase-architecture/SKILL.md) - Visual HTML refactoring report.
- `pr`: [references/engineering/pr/SKILL.md](references/engineering/pr/SKILL.md) - Pull request visual evidence and blast radius.
- `prototype`: [references/engineering/prototype/SKILL.md](references/engineering/prototype/SKILL.md) - Throwaway UI/logic prototypes.
- `research`: [references/engineering/research/SKILL.md](references/engineering/research/SKILL.md) - Primary-source technical research.
- `retro`: [references/engineering/retro/SKILL.md](references/engineering/retro/SKILL.md) - Coding session retrospective.
- `setup-matt-pocock-skills`: [references/engineering/setup-matt-pocock-skills/SKILL.md](references/engineering/setup-matt-pocock-skills/SKILL.md) - Repository setup.
- `tdd`: [references/engineering/tdd/SKILL.md](references/engineering/tdd/SKILL.md) - Red-green-refactor testing.
- `to-spec`: [references/engineering/to-spec/SKILL.md](references/engineering/to-spec/SKILL.md) - Spec synthesis.
- `to-tickets`: [references/engineering/to-tickets/SKILL.md](references/engineering/to-tickets/SKILL.md) - Tracer-bullet ticket graph.
- `triage`: [references/engineering/triage/SKILL.md](references/engineering/triage/SKILL.md) - Issue triage state machine.
- `wayfinder`: [references/engineering/wayfinder/SKILL.md](references/engineering/wayfinder/SKILL.md) - Large epic decision mapping.
- `wizard`: [references/engineering/wizard/SKILL.md](references/engineering/wizard/SKILL.md) - Interactive bash wizard generator.

### Productivity Suite (`references/productivity/`)
- `grill-me`: [references/productivity/grill-me/SKILL.md](references/productivity/grill-me/SKILL.md) - User-invoked grilling session.
- `grilling`: [references/productivity/grilling/SKILL.md](references/productivity/grilling/SKILL.md) - Core frontier decision-tree interview algorithm.
- `handoff`: [references/productivity/handoff/SKILL.md](references/productivity/handoff/SKILL.md) - Session compaction for fresh agents.
- `teach`: [references/productivity/teach/SKILL.md](references/productivity/teach/SKILL.md) - Stateful multi-session learning workspace.
- `to-questionnaire`: [references/productivity/to-questionnaire/SKILL.md](references/productivity/to-questionnaire/SKILL.md) - Stakeholder async questionnaires.
- `wait-what`: [references/productivity/wait-what/SKILL.md](references/productivity/wait-what/SKILL.md) - Message re-pitcher with glossary vocabulary.
- `writing-for-agents`: [references/productivity/writing-for-agents/SKILL.md](references/productivity/writing-for-agents/SKILL.md) - Authoring agent instructions and skills.

### In-Progress & Systems (`references/in-progress/`)
- `ea`: [references/in-progress/ea/SKILL.md](references/in-progress/ea/SKILL.md) - Single-session executive assistant and goal coordination (renamed from `chief-of-staff`).
- `claude-handoff`: [references/in-progress/claude-handoff/SKILL.md](references/in-progress/claude-handoff/SKILL.md) - Background agent handoff.
- `loop-me`: [references/in-progress/loop-me/SKILL.md](references/in-progress/loop-me/SKILL.md) - Workflow spec grilling.
- `perfect-docs`: [references/in-progress/perfect-docs/SKILL.md](references/in-progress/perfect-docs/SKILL.md) - Documentation polishing and accuracy checks.
- `setup-ts-deep-modules`: [references/in-progress/setup-ts-deep-modules/SKILL.md](references/in-progress/setup-ts-deep-modules/SKILL.md) - Dependency-cruiser module boundary enforcement.
- `software-factory`: [references/in-progress/software-factory/SKILL.md](references/in-progress/software-factory/SKILL.md) - Autonomous factory vocabulary.
- `writing-beats`: [references/in-progress/writing-beats/SKILL.md](references/in-progress/writing-beats/SKILL.md) - Journey beat structuring.
- `writing-fragments`: [references/in-progress/writing-fragments/SKILL.md](references/in-progress/writing-fragments/SKILL.md) - Raw fragment mining.
- `writing-shape`: [references/in-progress/writing-shape/SKILL.md](references/in-progress/writing-shape/SKILL.md) - Article paragraph shaping.

### Miscellaneous Tooling (`references/misc/`)
- `git-guardrails-claude-code`: [references/misc/git-guardrails-claude-code/SKILL.md](references/misc/git-guardrails-claude-code/SKILL.md) - Dangerous git hook blocker.
- `migrate-to-shoehorn`: [references/misc/migrate-to-shoehorn/SKILL.md](references/misc/migrate-to-shoehorn/SKILL.md) - TypeScript shoehorn migration.
- `scaffold-exercises`: [references/misc/scaffold-exercises/SKILL.md](references/misc/scaffold-exercises/SKILL.md) - Exercise scaffold generator.

