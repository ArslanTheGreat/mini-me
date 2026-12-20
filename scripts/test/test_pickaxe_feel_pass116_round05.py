"""Pickaxe feel pass 116 round 05: runtime name-string class has four files and source lines (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round05Test(unittest.TestCase):

    def test_round05(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for token in ('GemkinData.luau', 'FindFirstChild("GemkinData")', 'HudButtons', 'SeamRush.luau', 'VillageCavern.luau', 'sibling("SeamRush")', 'sibling("VillageCavern")', 'PhysicalMining', 'SKIP dynamic'):
            self.assertIn(token, d)
        for name in RUNTIME:
            self.assertIn(Path(name).name, d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
