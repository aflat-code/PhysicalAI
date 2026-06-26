from __future__ import annotations

import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "third_party" / "LIBERO"
REPO = "https://github.com/Lifelong-Robot-Learning/LIBERO.git"


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)

    if TARGET.exists():
        print(f"LIBERO source already exists: {TARGET}")
    else:
        subprocess.run(["git", "clone", REPO, str(TARGET)], check=True)

    config_dir = ROOT / ".libero"
    config_dir.mkdir(parents=True, exist_ok=True)

    benchmark_root = TARGET / "libero" / "libero"
    datasets = ROOT / "data" / "libero" / "datasets"
    datasets.mkdir(parents=True, exist_ok=True)

    config = "\n".join(
        [
            f"assets: {benchmark_root / 'assets'}",
            f"bddl_files: {benchmark_root / 'bddl_files'}",
            f"benchmark_root: {benchmark_root}",
            f"datasets: {datasets}",
            f"init_states: {benchmark_root / 'init_files'}",
            "",
        ]
    )
    (config_dir / "config.yaml").write_text(config, encoding="utf-8")

    print(f"LIBERO source: {TARGET}")
    print(f"LIBERO config: {config_dir / 'config.yaml'}")
    print("Use this when running scripts or notebooks:")
    print("  export PYTHONPATH=\"$PWD/third_party/LIBERO:$PYTHONPATH\"")
    print("  export LIBERO_CONFIG_PATH=\"$PWD/.libero\"")


if __name__ == "__main__":
    main()
