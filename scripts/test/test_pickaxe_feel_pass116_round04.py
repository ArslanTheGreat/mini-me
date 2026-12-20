"""Pickaxe feel pass 116 round 04: tests-only class counts 34 specs + 3 beta + 3 rig + 19 probes (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round04Test(unittest.TestCase):

    def test_round04(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for token in ("59", "34", "Headless spec", "grade.spec", "scripts/rig", "19", "tools/probe", "SAVE-SAFETY", "REFUSED"):
            self.assertIn(token, d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
