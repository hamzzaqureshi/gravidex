# Autoresearch Loop Protocol

Adapted from `karpathy/autoresearch` (`README.md` and `program.md`, MIT).

## Repository Layout

- `prepare.py` — Fixed constants, one-time data download, BPE tokenizer training, dataloader, and `evaluate_bpb`. **Read-only.**
- `train.py` — Full GPT model, optimizer (Muon + AdamW), and training loop. **Single editable file.**
- `program.md` — Human-edited research instructions for the autonomous agent.
- `pyproject.toml` — Pinned dependencies. Do not install new packages during runs.

## Environment Setup

Install `uv` via a package manager (`pipx install uv`, `pip install uv`, or `brew install uv`), then:

```bash
uv sync
uv run prepare.py   # one-time data shards + tokenizer (~2 min)
uv run train.py     # manual baseline check (~5 min)
```

Verify `~/.cache/autoresearch/` contains data shards and tokenizer before starting a loop.

## Branch & Ledger Setup

1. Propose a dated run tag (e.g. `mar15`) and branch `autoresearch/<tag>` from `master`.
2. Initialize an untracked `results.tsv` using `scripts/experiment_ledger.py init results.tsv`.
3. Never commit `results.tsv`.
4. Always run the unmodified baseline first and log it with status `keep`.

## Fixed Metric & Constraints

- **Wall-clock budget:** 5 minutes training time per run (excluding startup/compilation).
- **Metric:** `val_bpb` (validation bits per byte, lower is better, vocab-size-independent).
- **VRAM:** Soft constraint; avoid dramatic memory blow-ups.
- **Simplicity criterion:** Weigh code complexity against improvement magnitude.
  - Small gain + 20 lines of hacky code -> usually `discard`.
  - Equal or slightly better `val_bpb` by deleting code -> always `keep`.
  - Any crash or timeout (> 10 minutes) -> kill, log `crash`, revert cleanly.

## Output Extraction

Redirect output so training logs never flood the agent context window:

```bash
uv run train.py > run.log 2>&1
grep "^val_bpb:\|^peak_vram_mb:" run.log
```

If grep returns nothing, inspect `tail -n 50 run.log` for the traceback. Fix trivial bugs (typo/import) and re-run; skip fundamentally broken ideas and log `crash`.

## TSV Schema

Tab-separated (never comma-separated):

```text
commit	val_bpb	memory_gb	status	description
a1b2c3d	0.997900	44.0	keep	baseline
b2c3d4e	0.993200	44.2	keep	increase LR to 0.04
c3d4e5f	1.005000	44.0	discard	switch to GeLU activation
d4e5f6g	0.000000	0.0	crash	double model width (OOM)
```

## Autonomous Loop

1. Inspect current branch and HEAD commit.
2. Edit only `train.py` with one clear hypothesis.
3. Commit the change (`git add train.py && git commit -m "<hypothesis>"`).
4. Run `uv run train.py > run.log 2>&1`.
5. Extract `val_bpb` and `peak_vram_mb` (convert MB / 1024 rounded to 0.1 GB).
6. Append one row to `results.tsv` (`keep`, `discard`, or `crash`).
7. If `val_bpb` improved (or tied with simpler code), keep the commit and advance. Otherwise `git reset --hard HEAD~1`.
8. Repeat continuously until stopped by the user or compute budget ends.
