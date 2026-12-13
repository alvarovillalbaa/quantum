from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import auth


class AuthenticationTests(unittest.TestCase):
    def test_serialization_units(self):
        self.assertEqual(auth.delay_ms(1_000_000), 52.944)
        self.assertEqual(auth.delay_ms(1_000_000, 4), 211.776)
        self.assertEqual(auth.delay_ms(1_000_000, 0), 0)
        self.assertEqual(auth.run(1), auth.run(2))

    def test_invalid_inputs(self):
        for rate in (0, -1, True, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                auth.delay_ms(rate)
        for pairs in (-1, 0.5, True):
            with self.assertRaises(ValueError):
                auth.delay_ms(1, pairs)

    def test_infrastructure_failure_is_not_rejection(self):
        with patch.object(auth.subprocess, "run") as call:
            call.return_value.returncode = 1
            call.return_value.stdout = b""
            with self.assertRaisesRegex(RuntimeError, "specific rejection"):
                auth._invoke("pkeyutl", wrong=True)

    def test_wrong_signature_size_aborts(self):
        with patch.object(auth, "_invoke", return_value=(b"too short", 1.0)):
            with self.assertRaisesRegex(RuntimeError, "signature size"):
                auth.measure()
