"""Full card suite twice has identical count and skips"""
from __future__ import annotations
import os, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_suite_twice_same_counts(self) -> None:
        doc = doc_text(self)
        if os.environ.get("CARD73_BOOTSTRAP") == "1":
            self.assertIn("Target 2", doc)
            return
        p1 = CAPTURES / "suite-run1.log"
        p2 = CAPTURES / "suite-run2.log"
        pc = CAPTURES / "suite-compare.log"
        self.assertTrue(p1.is_file(), "captures/card-audit-pass73/suite-run1.log missing")
        self.assertTrue(p2.is_file(), "captures/card-audit-pass73/suite-run2.log missing")
        self.assertTrue(pc.is_file(), "captures/card-audit-pass73/suite-compare.log missing")
        t1, t2 = read(p1), read(p2)
        c1, c2 = suite_counts(t1), suite_counts(t2)
        self.assertEqual(c1, c2, (c1, c2))
        self.assertIsNotNone(c1[0])
        self.assertIsNotNone(c1[1])
        self.assertEqual(c1[1], 34)
        self.assertIn("OK", t1.splitlines()[-1] if t1.splitlines() else "")
        self.assertIn("OK", t2.splitlines()[-1] if t2.splitlines() else "")
        compare = read(pc)
        self.assertIn(f"run1={c1[0]} run2={c2[0]}", compare)
        self.assertIn("IDENTICAL", compare)
        self.assertIn("Target 2", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
