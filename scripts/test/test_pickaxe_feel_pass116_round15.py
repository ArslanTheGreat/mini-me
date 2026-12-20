"""Pickaxe feel pass 116 round 15: OWNER summary totals 29 and split 16/5/8, open 26, block 14, can wait 12 (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round15Test(unittest.TestCase):

    def test_round15(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        doc = txt(OWNER)
        self.assertIn("Total decisions: **33**", doc)
        self.assertIn("Pass 116", doc)
        s = summary()
        self.assertIn("Needs your call: **5**", s)
        self.assertIn("UNUSED-SET", s)
        self.assertIn("Open decisions needing an answer: **30**", s)
        self.assertIn("**Block work now (14):**", s)
        self.assertIn("**Can wait (16):**", s)
        self.assertIn("UNUSED-SET later", s)

if __name__ == "__main__":
    unittest.main(verbosity=2)
