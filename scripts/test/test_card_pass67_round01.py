"""Target 1 slow walk from anwe to coby flips the prompt once and stays."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_slow_walk_one_flip(self) -> None:
        doc = report_text(self)
        seq = walk_line()
        self.assertEqual(len(seq), 101)
        self.assertEqual(flips(seq), 1)
        self.assertEqual(seq[0]["id"], "anwe")
        self.assertEqual(seq[-1]["id"], "coby")
        ids = [r["id"] for r in seq]
        self.assertEqual(ids[:ids.index("coby")].count("anwe"), ids.index("coby"))
        self.assertIn("flips once and stays", doc.lower())
        self.assertIn("walk slowly", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
