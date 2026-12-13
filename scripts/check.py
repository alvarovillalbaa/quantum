"""Focused standard-library suite for the quantum projects only."""

import json
from pathlib import Path
import sys
import unittest


def main():
    root = Path(__file__).resolve().parents[1]
    projects = json.loads((root / "research-workspace.json").read_bytes())["projects"]
    missing = [p["path"] for p in projects
               if not (root / p["path"] / (p["module"] + ".py")).is_file()]
    if missing:
        sys.exit("Missing projects: " + ", ".join(missing)
                 + ". Run git submodule update --init --recursive in a clean checkout.")

    import lab

    suite = unittest.TestSuite()
    for path in [p / "tests/unit" for p in lab.PATHS.values()] + [lab.ROOT / "tests/integration"]:
        suite.addTests(unittest.TestLoader().discover(str(path)))
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    sys.exit(not result.wasSuccessful())


if __name__ == "__main__":
    main()
