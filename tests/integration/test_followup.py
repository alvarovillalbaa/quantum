import unittest

import lab
import bellman
import crossover


class FollowupTests(unittest.TestCase):
    def test_exact_expectation(self):
        def contact(bits, p):
            return dict(bits=bits, delay=1, slack=1, p=p)
        rows = [[contact(10, 0.9), contact(8, 1)], [contact(10, 0.9), contact(0, 0)]]
        result = bellman.compare(rows, [10, 10])
        self.assertAlmostEqual(result["exact"], 17 / 20)
        self.assertAlmostEqual(result["greedy"], 9.9 / 20)
        missed = bellman.compare(rows, [10, 10], inverted=True)
        self.assertAlmostEqual(missed["exact"], 1 / 20)

    def test_one_pair_formula(self):
        from math import sin
        result = crossover.crossover(1, 0.2, 0.5, 0.3)
        error = 0.5 - 0.3**2 * 0.5 * sin(0.4)**2 / 4
        for key in ("product_error", "singlet_error"):
            self.assertAlmostEqual(result[key], error)
        self.assertAlmostEqual(result["relative_pair_efficiency"], 1)

    def test_two_pair_likelihood(self):
        # Two independent binary observations. Sum all four ordered strings.
        states = (0, 1)
        p, q = (0.25, 0.75), (0.75, 0.25)
        risk = sum(min(p[i]*p[j], q[i]*q[j]) / 2 for i in states for j in states)
        self.assertAlmostEqual(crossover.conditional_errors(2, p[0], q[0])[2], risk)
