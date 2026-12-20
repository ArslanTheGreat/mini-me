"""Target 3 companion steps aside a find plinth with the same clearance as an NPC."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_find_plinth_avoid(self) -> None:
        report_text(self)
        src = comp()
        block = between(src, "local function avoidNpcCFrame(rootPart, target, now)", "local function rebuildCards()")
        self.assertIn("NPC_CLEARANCE", block)
        self.assertIn("nearest.X + flatDir.X * NPC_CLEARANCE", block)
        out = model_npc_avoid((0, 0, 0), (4.0, -1.7, 0.5), [(4.0, 0.0, 0.0)])
        d = math.sqrt((out[0] - 4.0) ** 2 + (out[2] - 0.0) ** 2)
        self.assertGreaterEqual(d, 4.5 - 1e-6)
        self.assertNotEqual((round(out[0], 2), round(out[2], 2)), (4.0, 0.0))

if __name__ == "__main__":
    unittest.main(verbosity=2)
