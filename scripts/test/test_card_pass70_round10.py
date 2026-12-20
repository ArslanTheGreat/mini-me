"""Target 3 not in the NPC walk path or blocking the prompt; talk overlay still hides cards."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_npc_not_blocking_prompt(self) -> None:
        report_text(self)
        src = comp()
        block = between(src, "local function avoidNpcCFrame(rootPart, target, now)", "local function rebuildCards()")
        self.assertIn("if dist < NPC_CLEARANCE then", block)
        self.assertIn("along > 0 and side < NPC_CLEARANCE", block)
        self.assertIn("rightFlat", block)
        self.assertIn('return pg:GetAttribute("HG_TalkOpen")', src)
        self.assertIn('safeShown("HG_TalkScreen", "HG_TalkBox")', src)
        out = model_npc_avoid((0, 0, 0), (1.5, -1.7, 0.5), [(4, 0, 0)])
        self.assertGreaterEqual(math.sqrt((out[0] - 4) ** 2 + (out[2]) ** 2), 4.5)

if __name__ == "__main__":
    unittest.main(verbosity=2)
