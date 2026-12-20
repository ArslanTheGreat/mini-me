"""Pickaxe feel pass 116 round 16: contents, labels 29 and old rows 1-28 keep numbering (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round16Test(unittest.TestCase):

    def test_round16(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        doc = txt(OWNER)
        self.assertIn("[UNUSED-SET](#UNUSED-SET)", doc)
        labs = labels()
        self.assertEqual(len(labs), 37)
        self.assertEqual(labs[23:28], ["PARSE-MOVE", "MOVE-LAYER", "LIVE-PARTY", "GEMKIN-MAP", "MINING-DUP"])
        self.assertEqual(labs[28], "UNUSED-SET")
        self.assertEqual(labs[29:], ["TEXT-NPC-1", "TEXT-NPC-2", "TEXT-NPC-3", "TEXT-NPC-4", "ROSTER-1", "ROSTER-2", "ROSTER-3", "ROSTER-4"])
        for n, lab in enumerate(labs, 1):
            self.assertRegex(doc, rf"(?m)^## {n}\. {re.escape(lab)} - ")

if __name__ == "__main__":
    unittest.main(verbosity=2)
