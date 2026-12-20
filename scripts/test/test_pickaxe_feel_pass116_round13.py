"""Pickaxe feel pass 116 round 13: OWNER row 29 UNUSED-SET has all six row parts (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round13Test(unittest.TestCase):

    def test_round13(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        doc = txt(OWNER)
        self.assertRegex(doc, r"(?m)^## 29\. UNUSED-SET - ")
        self.assertIn('<a id="UNUSED-SET"></a>', doc)
        part = owner_section("UNUSED-SET")
        for token in ("**Question:**", "**Options:**", "**Real files and lines:**", "**If we do nothing:**", "**Recommendation:**"):
            self.assertIn(token, part)

if __name__ == "__main__":
    unittest.main(verbosity=2)
