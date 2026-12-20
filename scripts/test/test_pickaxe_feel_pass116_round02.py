"""Pickaxe feel pass 116 round 02: class counts table sums to 225 (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round02Test(unittest.TestCase):

    def test_round02(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        self.assertIn("125", d)
        self.assertIn("59", d)
        self.assertIn("4", d)
        self.assertIn("37", d)
        for token in ("Loaded directly by Studio", "Used only by tests", "Reached by a name string at runtime", "Truly unreferenced"):
            self.assertIn(token, d)
        self.assertEqual(sum(COUNTS[k] for k in ("direct", "tests", "runtime", "unreferenced")), 225)

if __name__ == "__main__":
    unittest.main(verbosity=2)
