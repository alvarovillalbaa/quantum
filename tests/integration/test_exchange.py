import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import lab
import study


class ExchangeTests(unittest.TestCase):
    def test_archive_projection(self):
        self.assertEqual(study.reference.compare()["positive_proxy_zero_source"], 16)
        self.assertEqual([x[0][2] for x in study.catalogue().values()], [62033, 151424, 336358])

    def test_distinct_geometry(self):
        groups = []
        for family in ("telegraph", "renewal", "variable"):
            cases, worlds = study.episodes(lab.CFG, 5, 24, family, study.catalogue())
            self.assertEqual(len(set(c["id"] for c in cases)), len(cases))
            groups.append({x[0] for _, w in worlds for row in w for x in row})
        self.assertEqual(sum(map(len, groups)), len(set.union(*groups)))

    def test_holdout_replays(self):
        frozen = dict(fixed="periodic", adaptive="adaptive", plan="h2-w1")
        args = lab.CFG, "confirm", 34, 24, 0.72, 0, frozen
        out = study.batch(*args)
        self.assertEqual(lab.encode(out), lab.encode(study.batch(*args)))
        self.assertNotIn("QP-04", out)
        for row in out["QC-03"]["episodes"]:
            self.assertLessEqual(row["aware"], row["oracle"])
            if row["condition"] == "deferred":
                self.assertEqual(row["aware"], row["blind"])

    def test_append_only(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "record"
            lab.seal(path, {"a": 1})
            lab.seal(path, {"a": 1})
            with self.assertRaises(ValueError):
                lab.seal(path, {"a": 2})
            path.write_bytes(b'{"a":2,"a":2}')
            with self.assertRaises(ValueError):
                lab.read(path)

    def test_interrupt_resume_and_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            owners = {k: base / k for k in lab.PATHS}
            with patch.object(lab, "ROOT", base), patch.object(lab, "PATHS", owners), \
                 patch.object(lab, "INDEX", base / "index"), patch.object(lab, "sources", return_value=[]):
                with patch.object(lab, "calculate", side_effect=KeyboardInterrupt):
                    with self.assertRaises(KeyboardInterrupt):
                        lab.execute("foundation", {})
                self.assertFalse(lab.index("foundation").exists())
                seed = lab.read(lab.INDEX / "foundation.request.json")["record"]["seed"]
                with patch.object(lab, "calculate", return_value={"QC-01": {"ok": 1}}):
                    lab.execute("foundation", {})
                self.assertEqual(lab.read(lab.index("foundation"))["binding"]["record"]["seed"], seed)
                self.assertIn("foundation", lab.verify())
                lab.output_path("foundation", "QC-01").write_bytes(b"{}")
                with self.assertRaises(ValueError):
                    lab.verify()
