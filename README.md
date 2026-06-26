# PhysicalAI

Local learning environment for Physical AI experiments on this Mac.

The first target is a uv-managed LeRobot workspace for learning the flow from
dataset inspection to SmolVLA inference and, where practical on macOS, LIBERO
experiments.

## Setup

```bash
uv init --python 3.12
uv add "lerobot[smolvla]==0.5.1" jupyterlab ipykernel matplotlib imageio
```

Run commands through uv:

```bash
uv run python main.py
uv run jupyter lab
```

This repository intentionally keeps local environments, uv caches, downloaded
datasets, model weights, and generated videos out of Git.
