"""Pickaxe feel pass 116 round 18: scope and guards say no delete, move, rename, source change, Studio Play (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round18Test(unittest.TestCase):

    def test_round18(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC).lower()
        for token in ("test only", "no deletion", "no move", "no rename", "no source change", "0 studio play frames", "no studio writes", "no save", "no publish"):
            self.assertIn(token, d)
        self.assertIn("docs/owner-decisions.md", d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
