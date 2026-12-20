# nanochat and nanoGPT Guide

Verified entrypoints from `karpathy/nanochat` and `karpathy/nanoGPT` (MIT).

## nanochat (Recommended Active Harness)

Minimal full-stack LLM training harness covering tokenization, pretraining, midtraining, supervised finetuning (SFT), RL, evaluation, and CLI chat.

### Setup

```bash
uv sync --extra gpu    # CUDA (A100/H100/etc.)
uv sync --extra cpu    # CPU-only or Apple Silicon MPS
source .venv/bin/activate
```

### Core Pipeline Entrypoints

| Stage | Script / Command | Purpose |
|---|---|---|
| Reference speedrun | `bash runs/speedrun.sh` | Full end-to-end GPT-2 grade training run |
| CPU / MPS smoke run | `bash runs/runcpu.sh` | Scaled-down local verification |
| Tokenizer | `python -m scripts.tok_train` | Train BPE tokenizer |
| Pretraining | `OMP_NUM_THREADS=1 torchrun --standalone --nproc_per_node=8 -m scripts.base_train -- ...` | Base transformer training (`--depth` scales width/heads/LR/horizon) |
| Base evaluation | `python -m scripts.base_eval` | Compute `val_bpb` and DCLM `core_metric` (uses `nanochat/core_eval.py`) |
| Supervised finetune | `python -m scripts.chat_sft` | Chat SFT stage |
| RL stage | `python -m scripts.chat_rl` | Reinforcement learning stage |
| Interactive CLI | `python -m scripts.chat_cli -p "hello"` | Inference and smoke testing |

### Precision Controls

- `NANOCHAT_DTYPE=float32 python -m scripts.chat_cli -p "hello"` (force fp32)
- `NANOCHAT_DTYPE=bfloat16 torchrun --nproc_per_node=8 -m scripts.base_train` (force bf16)
- `float16` automatically enables `GradScaler` in `base_train.py` to avoid gradient underflow.

### Key Metrics

- `val_bpb`: validation bits per byte (lower is better).
- `core_metric`: DCLM CORE benchmark score (OpenAI GPT-2 1.6B baseline = `0.256525`).
- Wall-clock time-to-GPT-2 on 8xH100 (reference speedrun leaderboard).

## nanoGPT (Legacy, Read-Mostly)

Maintained for posterity; prefer `nanochat` for new experiments.

### Quick Start & Finetuning

```bash
# 1. Prepare dataset once
python data/shakespeare_char/prepare.py
# Or OpenWebText for GPT-2 reproduction
python data/openwebtext/prepare.py

# 2. Train on GPU
python train.py config/train_shakespeare_char.py

# 3. CPU / small laptop smoke test
python train.py config/train_shakespeare_char.py \
  --device=cpu --compile=False --eval_iters=20 --log_interval=1 --block_size=64

# 4. Finetune pretrained GPT-2
python train.py config/finetune_shakespeare.py

# 5. Sample text
python sample.py --out_dir=out-shakespeare-char
```

### GPT-2 Evaluation Baselines

```bash
python train.py config/eval_gpt2.py
python train.py config/eval_gpt2_medium.py
python train.py config/eval_gpt2_large.py
python train.py config/eval_gpt2_xl.py
```

When changing `model.py` or `train.py` in nanoGPT, always preserve config override compatibility and run a fast CPU/single-GPU step check before launching multi-hour training.
