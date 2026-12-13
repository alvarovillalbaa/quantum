"""Check capacity by default. An explicit --install runs the serialized setup."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
GUARD = Path.home() / "Library/Application Support/LocalStorageGuard/storage_guard.py"
CMD = """set -eu
export UV_NO_CACHE=1 UV_PYTHON_DOWNLOADS=never PYTHONDONTWRITEBYTECODE=1
if [ ! -e .venv ]; then
    uv venv --python python3.12 .venv
    touch .venv/quantum-owned
fi
test -f .venv/quantum-owned || exit 3
if [ ! -e requirements.lock ]; then
    uv pip compile --python .venv/bin/python --generate-hashes requirements.in -o requirements.lock
fi
uv pip sync --python .venv/bin/python --require-hashes --strict requirements.lock
.venv/bin/python -B -c 'import numpy, scipy, qutip, skyfield, ortools, statsmodels, sympy, matplotlib'
.venv/bin/python -B scripts/satquma.py
.venv/bin/python -B scripts/check.py
.venv/bin/python -B scripts/full_reference.py
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", action="store_true")
    args = parser.parse_args()
    command = [sys.executable, "-B", str(GUARD)]
    code = subprocess.call(command + ["preflight", "--need-gib", "8"])
    if code or not args.install:
        return code
    for name in (".external", ".venv", "requirements.lock", "requirements.in"):
        if (ROOT / name).is_symlink():
            raise ValueError(f"refusing linked {name}")
    os.chdir(ROOT)
    return subprocess.run(command + ["setup", "--need-gib", "8"],
                          text=True, input=CMD).returncode


if __name__ == "__main__":
    sys.exit(main())
