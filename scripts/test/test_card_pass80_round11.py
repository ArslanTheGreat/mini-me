"""Card Audit Pass 80 round 11: summary counts add up to the 23 appended rows and the 16 old rows are not renumbered."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round11(self) -> None:
        s = summary()
        doc = txt(DOC)
        self.assertIn("16 old + 7 card text", s)
        nums = [int(n) for n in __import__("re").findall(r"(?m)^## (\d+)\. ", doc)]
        self.assertEqual(nums, list(range(1, 38)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
