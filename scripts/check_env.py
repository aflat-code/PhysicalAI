from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LIBERO_SOURCE_CANDIDATES = [
    ROOT / "third_party" / "LIBERO",
    *ROOT.glob(".uv-cache/git-v0/checkouts/*/*"),
]


def configure_local_paths() -> Path | None:
    os.environ.setdefault("LIBERO_CONFIG_PATH", str(ROOT / ".libero"))
    os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache" / "matplotlib"))
    Path(os.environ["LIBERO_CONFIG_PATH"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    for candidate in LIBERO_SOURCE_CANDIDATES:
        if (candidate / "libero" / "libero" / "__init__.py").exists():
            sys.path.insert(0, str(candidate))
            return candidate
    return None


def ok(label: str, detail: str = "") -> None:
    suffix = f" - {detail}" if detail else ""
    print(f"[ok] {label}{suffix}")


def main() -> None:
    source = configure_local_paths()
    print(f"python: {sys.version.split()[0]}")
    print(f"libero source: {source if source else 'not found'}")

    torch = importlib.import_module("torch")
    ok("torch", torch.__version__)
    ok("torch mps available", str(torch.backends.mps.is_available()))

    importlib.import_module("lerobot")
    ok("lerobot import")

    from lerobot.datasets.lerobot_dataset import LeRobotDataset  # noqa: F401

    ok("LeRobotDataset import")

    from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy  # noqa: F401

    ok("SmolVLAPolicy import")

    if source is None:
        print("[warn] LIBERO source was not found. Run `uv run python scripts/setup_libero_source.py`.")
        return

    from libero.libero import benchmark

    suites = sorted(benchmark.get_benchmark_dict().keys())
    ok("LIBERO benchmark import", ", ".join(suites))

    from lerobot.envs.libero import LiberoEnv  # noqa: F401

    ok("LeRobot LiberoEnv import")


if __name__ == "__main__":
    main()
