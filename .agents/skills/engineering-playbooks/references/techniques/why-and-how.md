> Sources: `cursor/plugins@6e5454d` (`pstack/skills/how/SKILL.md`, `pstack/skills/why/SKILL.md`, MIT) and `PickleBoxer/pstack@01a3029` (`skills/why/references/epistemics.md`, `skills/why/references/sources/code-archaeology.md`, MIT)

# Why and How

Separate two distinct questions before editing unfamiliar code:
- **How** explains runtime behavior, data flow, ownership, and layering from the current code.
- **Why** explains motivation, tradeoffs, and design intent from the historical record.

Code shows what it does. It rarely proves why it exists.

## 1. How: Runtime Behavior and Architecture

Use for "how does X work?", code walkthroughs before editing, and placement or ownership questions ("where should this live?", "which module owns this?").

1. State your interpretation of the scope if it is ambiguous, so the user can redirect if needed.
2. Explore read-only (delegate to a read-only research subagent for large subsystems so raw reads stay out of main context).
3. Produce a mental model written for a senior engineer onboarding onto the subsystem:
   - Entry points, key types, and state ownership.
   - Control and data flow across boundaries.
   - Layering rules, invariants, and non-obvious failure modes.
   - Avoid line-by-line annotated source code dumps.

## 2. Why: Epistemic Code Archaeology

Use for "why does X work this way?", design rationale, regression history, postmortems, or explaining magic thresholds.

### Evidence Gathering Commands

```bash
# Commits touching a specific file (including renames)
git log --follow --oneline -n 20 -- <path>

# Commits that added or removed a literal symbol or threshold
git log -S "<symbol-or-value>" --oneline

# Line-range blame with full commit messages
git log -L <start>,<end>:<path>

# Pull request body, reviews, and comments (often the strongest signal)
gh pr view <number> --json title,body,author,createdAt,mergedAt,labels,comments,reviews,files

# Local ADRs and inline rationale notes
rg -n -C2 '(TODO|FIXME|HACK|XXX|NOTE|ADR)' <path>
rg -l '<symbol>' --glob '*test*'
```

### Five Epistemic Confidence Tiers

Place every claim in one tier and match your phrasing to the evidence:

| Tier | Criteria | Required Phrasing |
|---|---|---|
| **1. Direct** | Explicit written citation from an author (PR description, commit body, comment, ADR, test name, or postmortem). | Present tense with adjacent citation: "This exists because X (commit `abc123`)." |
| **2. Supported** | Multiple indirect pieces of evidence converge on the same conclusion without one explicit quote. | Derived wording citing all pieces: "The evidence points strongly to X: [pieces]." |
| **3. Inferred** | Reasonable interpretation of context with no explicit source confirming intent. | Hedged, showing the chain: "Given A and B, C appears likely because D." |
| **4. Speculative** | Plausible guess where other explanations fit equally well. | Explicitly speculative: "One possibility is X, with no direct evidence found." |
| **5. Unknown** | Searched the record and found no rationale. | State exactly what was searched: "Searched git history, PRs #12-#18, and ADRs; none explained threshold X." |

### Phrasing Rules

- Use causal verbs (`because`, `the reason is`, `was designed to`, `fixes`, `addresses`, `the team decided`) only with **Direct** or **Supported** citations adjacent.
- Use hedging phrases (`appears to`, `likely`, `suggests`, `is consistent with`, `one reading is`, `may have been`) for **Inferred** claims.
- Avoid certainty filler: `obviously`, `clearly`, `of course`, and minimizing `just`.

### Common Archaeology Pitfalls

- **Squash-merge flatlands:** Individual branch commits disappear on squash merge. Read the PR description and review threads.
- **Misleading commit messages:** "Small refactor" can hide behavior changes. Read the diff, not only the subject line.
- **Cargo-culted patterns:** Check whether the pattern originated earlier in another file and inspect that earlier commit.
- **Bot commits:** Skip Dependabot, Renovate, and automated backports when hunting for motivation.
- **Treating code as intent:** Do not cite "the function is named X" as proof of why the author chose the design. Intent lives in commits, PRs, comments, ADRs, and tests.

### Archaeology Output

Return for each relevant source:
- Exact quote (or concise summary clearly marked as summary).
- Commit SHA, PR number, or `file:line`.
- Author and date.
- Confidence tier (`Direct`, `Supported`, `Inferred`, `Speculative`, or `Unknown`).

Pair with [blast-radius.md](blast-radius.md) before changing risky code whose history matters.
