"""Focused standard-library suite for the quantum projects only."""

import sys
import unittest

import lab


def main():
    suite = unittest.TestSuite()
    for path in [p / "tests/unit" for p in lab.PATHS.values()] + [lab.ROOT / "tests/integration"]:
        suite.addTests(unittest.TestLoader().discover(str(path)))
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    sys.exit(not result.wasSuccessful())


if __name__ == "__main__":
    main()
