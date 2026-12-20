"""Target 3 find prompt and world label are not covered; plinth scan excludes ground and step parts."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_find_prompt_label_clear(self) -> None:
        report_text(self)
        src = comp()
        block = between(src, "local function collectNpcPrompts", "local function rebuildCards()")
        self.assertIn("^Find ground ", block)
        self.assertIn("^Find step", block)
        self.assertIn("^Find lip", block)
        self.assertIn("^Crest ", block)
        self.assertIn('if flat <= best and math.abs(dy) <= 8 then', between(src, "local function avoidNpcCFrame(rootPart, target, now)", "local function rebuildCards()"))
        out = model_npc_avoid((0, 0, 0), (1.0, -1.7, 1.0), [(4.0, 0.0, 0.0)])
        d = math.sqrt((out[0] - 4.0) ** 2 + (out[2] - 0.0) ** 2)
        self.assertGreaterEqual(d, 4.5 - 1e-6)

if __name__ == "__main__":
    unittest.main(verbosity=2)
