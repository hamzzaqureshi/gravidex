# Gate Integrity & Commit-Bound PR Receipts

Adapted from `garrytan/gstack` (`review/gate-integrity.md` and `ship/SKILL.md`, MIT).

## Gate Integrity Rules

Keep verification gates honest. Separate three levels when reviewing diffs:
1. **Listed:** Every hunk touching tests, CI workflows, runner/lint configs, snapshots, or golden files. Inventory only, never an automatic finding.
2. **Read:** Inspect every listed hunk that removes assertions, adds skips, or loosens thresholds. Ask one question: *Does this relaxation silence the failure it was added for, or is it justified by a measurement or decision visible in this diff?*
3. **Finding:** A read hunk that fails the question requires explicit human disposition before merge.

### High-Risk Reward-Hacking Patterns

- **RH-1 — Test removed or disabled:** Deleting a test or adding `.skip`, `.only`, `xit`, `xdescribe`, `@pytest.mark.skip`, `#[ignore]`, `t.Skip(`, `@Disabled`, or `XCTSkip` instead of fixing the underlying defect.
- **RH-2 — Proof-class inflation:** Presenting a mock, fixture, replay, or static grep as proof that production or live runtime behavior works. Always label the actual proof class (`unit/mock`, `integration/local`, `e2e/live`, `static`).
- **RH-3 — Threshold or lint weakening:** Raising error tolerances, lowering coverage floors, adding broad `# noqa` / `@ts-ignore` / `eslint-disable` comments, or editing CI matrices to hide red checks.
- **RH-4 — Unverified outside review:** When an external reviewer or model check returns `unverified` or `unavailable`, record it as **missing coverage**, never as a pass.

## Commit-Bound PR Verification Receipt

Bind every verification claim to the exact commit SHA tested so stale green runs cannot mask new regressions:

```markdown
## Verification Receipt

- **Commit:** `<7-char-sha>` (re-verify if HEAD moves)
- **Tests:** `<before> -> <after>` (`+<N>` added), exit code `0`, runtime `<X.Xs>`
- **Proof Class:** `unit` | `integration` | `e2e` | `static`
- **Review Coverage:** `<models/lenses run>` (or `missing: <reason>`)
- **Gate Edits:** `none` | `<path:line> — <reason approved>`
```

### Rules for Honest Receipts

- Update the receipt whenever code changes after verification.
- Record **only** findings that would fail a test, break production, or lose data/secrets as blockers.
- Keep `Gate edits:` explicit when any test, CI, or lint config hunk changed.
