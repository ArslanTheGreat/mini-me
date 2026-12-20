"""Target 3 NPC prompt scan and avoidance helper keep cards out of prompt space."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_npc_prompt_scan(self) -> None:
        doc = report_text(self)
        src = comp()
        self.assertIn("local NPC_CLEARANCE = 4.5", src)
        self.assertIn("local NPC_NEAR = 14", src)
        block = between(src, "local function collectNpcPrompts", "local function rebuildCards()")
        for token in ('"HG_TalkPrompt"', '"TalkPrompt"', 'IsA("ProximityPrompt")', "parent:IsA(\"BasePart\")", "table.insert(out, parent.Position)"):
            self.assertIn(token, block, token)
        self.assertIn("target = avoidNpcCFrame(r, target, t0 + t)", loop_src())
        self.assertIn("Target 3", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
