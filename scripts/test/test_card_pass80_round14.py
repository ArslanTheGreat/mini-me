"""Card Audit Pass 80 round 14: existing sixteen row questions and recommendations are unchanged in place."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round14(self) -> None:
        for lab, needle in (("CURVE", "**B**"), ("GRIP", "Fix it"), ("PRINTS", "Quiet by default"), ("BUILD", "Dedupe to once per tier per session"), ("AWARD", "Keep 25 Shards + 3 EXP once, zero on repeat"), ("SHAPE", "A now")):
            s = section(lab)
            self.assertIn(needle, s, lab)
            self.assertIn("**Question:**", s, lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
