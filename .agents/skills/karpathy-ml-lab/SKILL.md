---
name: karpathy-ml-lab
description: "Operational guide for Andrej Karpathy's ML and LLM repositories (autoresearch, nanochat, nanoGPT, llm.c, micrograd, llm-council, rendergit). Enforces fixed-budget autonomous experimentation, immutable eval boundaries, simplicity criterion, untracked results.tsv experiment ledgers, and C/CUDA parity checks."
license: MIT
---

# Karpathy ML Lab

Operational guide and experiment-ledger toolset for working inside Andrej Karpathy's ML, LLM training, and agentic-research repositories. Pair this skill with `karpathy-guidelines` for surgical code edits and `engineering-playbooks` (`hillclimb`) for general metric-driven optimization.

## Repository Router

| Repository | Scope | Key Editable Surface | Fixed / Guarded Surface | Primary Metric | Reference |
|---|---|---|---|---|---|
| `autoresearch` | Autonomous single-GPU LLM research loop | `train.py` | `prepare.py` (`evaluate_bpb`), `pyproject.toml` | `val_bpb` (lower is better, 5-min budget) | [autoresearch-loop.md](references/autoresearch-loop.md) |
| `nanochat` | Full-stack GPT pipeline (tok -> pretrain -> SFT -> RL -> CLI) | `scripts/`, model configs | `nanochat/core_eval.py`, reference leaderboard baseline | `val_bpb` and DCLM `core_metric` (GPT-2 ~0.2565) | [nanochat-and-nanogpt.md](references/nanochat-and-nanogpt.md) |
| `nanoGPT` | Minimal PyTorch GPT-2 training & finetuning (legacy) | `train.py`, `model.py`, `config/*.py` | `data/*/prepare.py` splits | validation loss (`val loss`) | [nanochat-and-nanogpt.md](references/nanochat-and-nanogpt.md) |
| `llm.c` | Raw C/CUDA LLM training and kernels | `train_gpt2.c`, `train_gpt2.cu`, `llmc/` | PyTorch reference outputs, `test_gpt2*` parity tests | exact numerical parity + tok/s + loss | [llmc-and-micrograd.md](references/llmc-and-micrograd.md) |
| `micrograd` | Educational scalar autograd engine | `micrograd/engine.py`, `nn.py` | PyTorch autograd numerical checks | exact forward/backward gradient match | [llmc-and-micrograd.md](references/llmc-and-micrograd.md) |
| `llm-council` | Multi-model anonymous peer-ranking & synthesis app | `backend/`, `frontend/` | Anonymization step before Stage 2 ranking | consensus quality across providers | [llm-tools-council-rendergit.md](references/llm-tools-council-rendergit.md) |
| `rendergit` | Flatten git repos to single HTML / CXML LLM view | CLI invocation flags | Source repository (read-only) | token footprint / clean rendering | [llm-tools-council-rendergit.md](references/llm-tools-council-rendergit.md) |

## Core Experimentation Discipline

1. **Freeze the evaluation harness.** Never edit `prepare.py`, dataset splits, or parity reference tensors during an experiment run.
2. **Isolate on a run branch.** Create a dedicated branch (`autoresearch/<tag>`) before changing training code.
3. **One change, one measurement.** Commit each candidate edit, redirect stdout/stderr (`> run.log 2>&1`) so logs do not flood context, and grep only summary metrics.
4. **Apply the simplicity criterion.** Keep an edit only if the metric improves past noise without ugly complexity. Equal metric with less code is a win (`keep`). Marginal gain with brittle complexity is a discard.
5. **Track every attempt in an untracked `results.tsv`.** Never commit `results.tsv`. Use `scripts/experiment_ledger.py` to initialize, log, validate, and summarize runs.
6. **Advance on keep, reset on discard/crash.** On timeout (>2x budget), kill the process, log `crash`, and revert cleanly.

## Experiment Ledger CLI (`scripts/experiment_ledger.py`)

Pure Python standard library tool for tab-separated `results.tsv` ledgers:

```bash
# Create header row
python3 scripts/experiment_ledger.py init results.tsv

# Record a run (status: keep | discard | crash)
python3 scripts/experiment_ledger.py log results.tsv \
  --commit a1b2c3d --val-bpb 0.997900 --memory-gb 44.0 --status keep --description "baseline"

# Print summary: total runs, best kept val_bpb, peak memory, counts by status
python3 scripts/experiment_ledger.py summary results.tsv
```

## When NOT to Activate
- General non-ML web or backend feature work (use `frontend-engineering`, `backend-engineering`, or `real-engineering`).
- Generic code refactoring or performance tuning outside ML training repos (use `engineering-playbooks`).
