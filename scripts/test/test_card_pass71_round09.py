"""Target 3 find plinth and crest scan feeds the same NPC avoidance."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_find_plinth_scan(self) -> None:
        doc = report_text(self)
        src = comp()
        self.assertIn("local FIND_PLINTH_PREFIX = \"Find \"", src)
        self.assertIn("local FIND_CREST_PREFIX = \"Crest \"", src)
        block = between(src, "local function collectNpcPrompts", "local function rebuildCards()")
        for token in ('"^Find "', '"^Crest "', '"^Find ground "', '"^Find step"', '"^Find lip"', "table.insert(out, item.Position)"):
            self.assertIn(token, block, token)
        self.assertIn("local function avoidNpcCFrame(rootPart, target, now)", src)
        self.assertIn("target = avoidNpcCFrame(r, target, t0 + t)", loop_src())
        self.assertIn("Target 3", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
