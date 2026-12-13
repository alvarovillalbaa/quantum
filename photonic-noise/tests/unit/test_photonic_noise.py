import math
import random
import unittest

import noise


class RotationTests(unittest.TestCase):
    def test_exact_born_paths(self):
        for theta in (0, 0.12, 0.31):
            for rho in (-1, 0, 0.8, 1):
                for lag in (1, 2, 5):
                    total = 0
                    for a in (-1, 1):
                        for b in (-1, 1):
                            x = math.cos(theta * a - math.pi / 4) ** 2
                            y = math.cos(theta * b - math.pi / 4) ** 2
                            total += (1 + a * b * rho**lag) * (2*x - 1) * (2*y - 1) / 4
                    self.assertAlmostEqual(total, noise.correlation(theta, rho, lag))

    def test_stationary_limits(self):
        stream = list(noise.trajectory(random.Random(2), -1, 8))
        self.assertTrue(all(x == -y for x, y in zip(stream, stream[1:])))
        self.assertEqual(len(set(noise.trajectory(random.Random(3), 1, 8))), 1)

    def test_invalid_inputs(self):
        for args in [(0.3, 0.7, 0), (0.3, 1.5, 2), (math.nan, 0.1, 1)]:
            with self.assertRaises(ValueError):
                noise.correlation(*args)

    def test_renewal(self):
        rng = random.Random(211)
        signs = list(noise.trajectory(rng, 1.0, 256, "renewal"))
        changes = [i for i in range(1, len(signs)) if signs[i] != signs[i-1]]
        self.assertGreater(len(changes), 1)
        self.assertEqual(len({t % 8 for t in changes}), 1)

    def test_variable(self):
        signs = list(noise.trajectory(random.Random(207), 1, 128, "variable"))
        self.assertEqual(len(set(signs[:64])), 1)
        self.assertEqual(len(set(signs[64:])), 2)

    def test_simulation_matches_moments(self):
        result = noise.run(117)
        for row in result["cells"]:
            self.assertLess(abs(row["diagonal_product"] - row["expected_product"]), 0.055)
            self.assertLess(abs(row["hv_error"] - result["expected_hv_error"]), 0.025)
