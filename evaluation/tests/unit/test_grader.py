"""T1. Closed examples with no outside datasets or candidate dependencies."""

import json
from math import nan, pi, sqrt
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import grader


class PhysicalReference(unittest.TestCase):
    def test_pure_diagonal_outputs(self):
        # A quarter turn in the polarization plane from D to A switches sign.
        for lag in range(1, 7):
            self.assertAlmostEqual(grader.physics(pi / 4, 1, lag), 1)
            self.assertAlmostEqual(grader.physics(pi / 4, -1, lag), (-1) ** lag)
            self.assertAlmostEqual(grader.physics(pi / 4, 0, lag), 0)

    def test_intermediate_born_weights(self):
        self.assertAlmostEqual(grader.physics(pi / 8, 0.6, 2), 0.18)
        self.assertAlmostEqual(grader.physics(0, 0.81, 3), 0)

    def test_reject_invalid_path_model(self):
        for args in [(0, 0, 0), (0, 0, 7), (0, 1.1, 2), (nan, 1, 1), (0, 0, True)]:
            with self.assertRaises(ValueError):
                grader.physics(*args)


class ExactSchedule(unittest.TestCase):
    def test_choose_lower_instantaneous_yield(self):
        self.assertEqual(grader.oracle([[9, 6], [10, 0]], [10, 6]), 1)

    def test_station_cap_and_horizon(self):
        self.assertEqual(grader.oracle([[100, 4], [100, 0]], [3, 5]), 7 / 8)
        self.assertEqual(grader.oracle([[100, 6]], [3, 9]), 0.5)
        self.assertEqual(grader.oracle([], [7]), 0)
        self.assertEqual(grader.oracle([[0, 0]], [7, 9]), 0)

    def test_reject_misshapen_or_large_problem(self):
        for rows, demand in [([], []), ([], [0]), ([[1]], [1, 2]), ([[True]], [1]),
                             ([[-1]], [1]), ([[0, 0]] * 20, [1, 1])]:
            with self.assertRaises(ValueError):
                grader.oracle(rows, demand)


def _sample(z):
    # 64 observations with sample standard error 1/sqrt(63).
    return [z / sqrt(63) + x for x in (-1, 1)] * 32


class PairedAssessment(unittest.TestCase):
    def test_planning(self):
        self.assertEqual(grader.size([-1, 0, 1], 0.1), 951)
        self.assertEqual(grader.size([0, 0], 0.1), 64)
        self.assertGreater(grader.size([-1, 0, 1], 0.0001), 100_000_000)

    def test_holm_step_down(self):
        results = grader.assess({"second": _sample(2), "first": _sample(-3)})
        first, second = results["first"], results["second"]
        self.assertAlmostEqual(first["p"], 0.002699796, places=8)
        self.assertAlmostEqual(first["p_holm"], 0.005399592, places=8)
        self.assertAlmostEqual(second["p_holm"], 0.045500264, places=8)
        self.assertEqual(first["verdict"], "worsened")
        self.assertEqual(second["verdict"], "improved")
        self.assertAlmostEqual(second["ci95"][0], (2 - 1.959964) / sqrt(63))
        json.dumps(results, allow_nan=False)

    def test_holm_tie_does_not_promote(self):
        for entry in grader.assess({"a": _sample(2), "b": _sample(-2)}).values():
            self.assertAlmostEqual(entry["p_holm"], 0.091000528, places=8)
            self.assertEqual(entry["verdict"], "inconclusive")

    def test_keep_zero_pairs_and_reject_degenerate_inference(self):
        for sample in ([0] * 64, [0.1] * 64, [0] * 60 + [0.1] * 4, [1, 2]):
            result = grader.assess({"x": sample, "y": _sample(2)})
            self.assertEqual(result["x"]["n"], len(sample))
            self.assertEqual(result["x"]["verdict"], "insufficient")
            self.assertEqual(result["x"]["p"], 1.0)
            self.assertIsNone(result["x"]["ci95"])
            self.assertEqual(result["y"]["verdict"], "inconclusive")

    def test_reject_bad_evidence(self):
        for sample, effect in [([1], 0.1), ([0, 1], 0), ([0, nan], 1), ([True, 1], 1)]:
            with self.assertRaises(ValueError):
                grader.size(sample, effect)
        for groups in ({"x": [1, 2]}, {"x": [nan, 1], "y": [2, 1]}):
            with self.assertRaises(ValueError):
                grader.assess(groups)


if __name__ == "__main__":
    unittest.main()
