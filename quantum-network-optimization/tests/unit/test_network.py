import unittest

from network import choose, released, serve


def slot(bits, slack=10):
    return {"bits": bits, "slack": slack, "delay": 10, "p": 1.0}


class SchedulingTests(unittest.TestCase):
    def test_deadline_and_common_scoring(self):
        plan = [[slot(9, 9), slot(7)]]
        actual = released(plan, [[9, 7]])
        self.assertEqual(actual, [[0, 7]])
        self.assertEqual(serve(plan, actual, [10, 10], aware=False), 0)
        self.assertEqual(serve(plan, actual, [10, 10]), 0.35)

    def test_reserve_unique_station_chance(self):
        plan = [[slot(10), slot(9)], [slot(10), slot(0)]]
        self.assertEqual(choose(plan, [10, 10]), 1)
        self.assertEqual(choose(plan[:1], [10, 10]), 0)
        self.assertEqual(serve(plan, [[10, 9], [10, 0]], [10, 10], horizon=2), 0.95)

    def test_gaps(self):
        with self.assertRaises(ValueError):
            serve([[slot(3)]], [], [10])
        with self.assertRaises(ValueError):
            released([[slot(3)]], [[1, 2]])
