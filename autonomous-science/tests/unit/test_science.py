import unittest

from science import run


class SearchTests(unittest.TestCase):
    def test_unseen_values_cannot_influence_proposals(self):
        rows = [{str(i): i / 6 for i in range(6)} for _ in range(24)]
        original = run(1, rows)
        for row in rows[16:]:
            row.update({k: 1 - v for k, v in row.items()})
        changed = run(1, rows)
        self.assertEqual(original["selected"], changed["selected"])
        self.assertNotEqual(original["mean_validation_service"], changed["mean_validation_service"])

    def test_partial_table(self):
        with self.assertRaises(ValueError):
            run(1, [{"a": 0}] * 24)
