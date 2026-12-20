"""Pickaxe feel pass 116 round 10: safest table count 12 and must-stay table 206 + old copies 7 (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round10Test(unittest.TestCase):

    def test_round10(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for token in ("Safest to remove later", "12", "Must stay", "206", "old copies", "keep for now"):
            self.assertIn(token, d)
        self.assertEqual(COUNTS["direct"]+COUNTS["tests"]+COUNTS["runtime"]+len(PARKED), 206)
        self.assertEqual(206 + len(OLD_COPIES) + SAFE_COUNT, 225)

if __name__ == "__main__":
    unittest.main(verbosity=2)
