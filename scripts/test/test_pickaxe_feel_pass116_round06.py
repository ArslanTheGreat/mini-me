"""Pickaxe feel pass 116 round 06: unreferenced split 7 old copies, 12 leftover, 18 parked (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round06Test(unittest.TestCase):

    def test_round06(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for token in ("7", "12", "18", "old copy of a live file", "leftover experiment", "parked"):
            self.assertIn(token, d)
        self.assertEqual(len(OLD_COPIES), 7)
        self.assertEqual(len(LEFTOVER), 12)
        self.assertEqual(len(PARKED), 18)
        self.assertEqual(len(OLD_COPIES)+len(LEFTOVER)+len(PARKED), 37)

if __name__ == "__main__":
    unittest.main(verbosity=2)
