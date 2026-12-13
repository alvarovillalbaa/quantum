import math
import unittest

import control


CASE = dict(id="sample", slots=64, pilots=16, theta=0.25, rho=0.91, efficiency=0.6)


class CausalControlTests(unittest.TestCase):
    def test_equal_budgets_even_at_limits(self):
        for n in (0, 1, 16, 63):
            case = dict(CASE, pilots=n)
            for policy in control.POLICIES:
                trace = []
                control._simulate(case, control._tape(1, case), policy, math.pi / 4, trace=trace)
                self.assertEqual(len(trace), 64)
                self.assertEqual(sum(pilot for pilot, _ in trace), n)

    def test_no_information(self):
        for case in (dict(CASE, rho=0), dict(CASE, efficiency=0), dict(CASE, pilots=0)):
            scores = control.run(13, [case], control.POLICIES)[0]
            for score in scores.values():
                self.assertAlmostEqual(score, math.sin(case["theta"])**2)
        scores = control.run(13, [CASE], control.POLICIES, angle_rad=0)[0]
        self.assertAlmostEqual(scores["adaptive"], scores["none"])

    def test_analytic_first_pilot(self):
        case = dict(CASE, slots=2, pilots=1)
        tape = [(1, 0, 0), (1, 1, 0)]
        mean = case["rho"] * math.sin(2 * case["theta"])
        delta = math.atan(mean * math.tan(2 * case["theta"])) / 2
        expected = math.sin(case["theta"] - delta)**2
        self.assertAlmostEqual(control._simulate(case, tape, "front", math.pi/4), expected)

    def test_no_lookahead(self):
        tape = control._tape(88, CASE)
        changed = tape[:12] + [(-1, 0, 0)] * 52
        for p in control.POLICIES:
            a, b = [], []
            control._simulate(CASE, tape, p, math.pi / 4, trace=a)
            control._simulate(CASE, changed, p, math.pi / 4, trace=b)
            self.assertEqual(a[:13], b[:13])

    def test_paired_reordering(self):
        cases = [dict(CASE, family=kind, id=kind) for kind in ("telegraph", "variable", "renewal")]
        a = control.run(22, cases, control.POLICIES)
        b = control.run(22, reversed(cases), reversed(control.POLICIES))
        self.assertEqual(a, b[::-1])

    def test_reject_invalid(self):
        for case in (dict(CASE, pilots=64), dict(CASE, efficiency=1.1), dict(CASE, theta=math.nan)):
            with self.assertRaises(ValueError):
                control.run(1, [case], ["periodic"])
        with self.assertRaises(ValueError):
            control.run(1, [CASE], ["unregistered"])
