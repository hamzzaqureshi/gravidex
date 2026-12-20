# llm.c and micrograd Guide

Verified workflows from `karpathy/llm.c` and `karpathy/micrograd` (MIT).

## llm.c (Raw C / CUDA LLM Training)

Zero-PyTorch-runtime C and CUDA implementation of GPT-2/GPT-3 training. When modifying kernels or training loops, **always prove numerical parity against the reference tests before measuring throughput**.

### Quick Start Commands

| Mode | Build & Run | Notes |
|---|---|---|
| Dataset prep | `python dev/data/tinyshakespeare.py` | Creates binary token shards |
| PyTorch reference | `python train_gpt2.py` | Generates reference weights/activations/losses |
| CPU training | `make train_gpt2` | Pure C baseline |
| 1-GPU FP32 CUDA | `make train_gpt2fp32cu` | Good for debugging numerical divergence |
| CUDA + cuDNN FlashAttn | `make train_gpt2cu USE_CUDNN=1` | High-throughput bf16/mixed precision |
| Multi-GPU MPI | `make train_gpt2cu && mpirun -np <N> ./train_gpt2cu` | Data-parallel training |

### Mandatory Parity Checks

Run after any kernel, precision, or memory-layout change:

```bash
make test_gpt2 && ./test_gpt2
make test_gpt2cu PRECISION=FP32 && ./test_gpt2cu
make test_gpt2cu USE_CUDNN=1 && ./test_gpt2cu
```

### Sweep Hygiene

- Redirect each sweep run to its own log file and pin seed/precision flags explicitly.
- Never compare throughput between different `PRECISION` or `USE_CUDNN` settings without labeling both.

## micrograd (Scalar Autograd Engine)

Minimal educational DAG autograd library (`Value` engine ~100 LOC, `nn.py` ~50 LOC).

### Verification Pattern

When adapting or testing `micrograd/engine.py`, verify both forward values and analytical gradients against PyTorch autograd using the same inputs and tolerance:

```python
from micrograd.engine import Value

a = Value(-4.0)
b = Value(2.0)
c = a + b
d = a * b + b**3
g = (c - d) ** 2 / 2.0 + 10.0 / ((c - d) ** 2)
g.backward()
# Compare g.data, a.grad, b.grad against torch.tensor(..., requires_grad=True)
```

Keep `engine.py` free of external dependencies and scalar-only unless explicitly extending to tensors.
