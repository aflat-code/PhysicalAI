# PhysicalAI

Local uv-based learning environment for Physical AI, LeRobot, SmolVLA, and
LIBERO on macOS.

The first notebook teaches the flow from robot observations to VLA action
chunks:

```text
images + proprio + language
  -> LeRobot preprocess
  -> SmolVLA
  -> action chunk
  -> postprocess
  -> LIBERO rollout / analysis
```

## Quick Start

Clone the repository and install the locked uv environment.

```bash
git clone https://github.com/aflat-code/PhysicalAI.git
cd PhysicalAI
uv sync
```

Set up the LIBERO source tree and local LIBERO config. These files are kept out
of Git because they are local dependencies and generated paths.

```bash
uv run python scripts/setup_libero_source.py
```

Check the environment.

```bash
uv run python scripts/check_env.py
```

Open JupyterLab.

```bash
JUPYTER_DATA_DIR="$PWD/.jupyter/data" \
JUPYTER_CONFIG_DIR="$PWD/.jupyter/config" \
JUPYTER_RUNTIME_DIR="$PWD/.jupyter/runtime" \
IPYTHONDIR="$PWD/.ipython" \
uv run jupyter lab
```

Then open:

```text
notebooks/01_lerobot_smolvla_libero_local.ipynb
notebooks/02_robot_learning_tutorial_ja.ipynb
```

The notebook includes a lightweight LIBERO simulator run by default:

- create a `LiberoEnv`
- inspect `reset()` observations
- convert simulator observations into LeRobot policy inputs
- call `env.step(action)`
- save a short zero-action rollout video under `outputs/`

The second notebook is a Japanese robot-learning tutorial based on the LeRobot
Robot Learning Tutorial. It supports two training profiles:

- `light`: default Mac-friendly mode with a tiny imitation-learning example
- `full`: optional real `LeRobotDataset` + ACT training path for heavier runs

## Notes for macOS

This environment is optimized for learning and inspection on a Mac. The
notebook starts with lightweight import and shape checks. Hugging Face dataset
downloads and SmolVLA checkpoint downloads are controlled by explicit flags in
the notebook.

Large files are intentionally not committed:

- `.venv/`
- `.uv-cache/`
- `.uv-python/`
- `.libero/`
- `.cache/`
- `third_party/`
- `data/`
- `models/`
- generated rollout videos

## Useful Commands

```bash
uv run python main.py
uv run python scripts/check_env.py
uv run jupyter lab
git status --short
```
