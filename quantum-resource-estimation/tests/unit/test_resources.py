import unittest

from resources import rank, run


class ResourcesTests(unittest.TestCase):
    def test_reversal_on_unit_cost(self):
        rows = [dict(condition="tight", base=0.1, memory=0.5, bandwidth=0.3)]
        result = run(rows)["tight"]
        self.assertEqual(result["equal"]["choice"], "memory")
        self.assertEqual(result["costly_memory"]["choice"], "bandwidth")

    def test_keep_or_refuse(self):
        self.assertEqual(rank([dict(base=1, alt=0.3)], {"alt": 1})["choice"], "keep")
        with self.assertRaises(ValueError):
            rank([dict(base=0)], {"alt": 0})
