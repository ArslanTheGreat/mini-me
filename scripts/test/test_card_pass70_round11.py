"""Target 3 card is never pushed into the NPC when the player stands beside one."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_npc_not_pushed_into(self) -> None:
        report_text(self)
        src = comp()
        block = between(src, "local function avoidNpcCFrame(rootPart, target, now)", "local function rebuildCards()")
        self.assertIn("Vector3.new(cand.X - nearest.X, 0, cand.Z - nearest.Z)", block)
        self.assertIn("nearest.X + flatDir.X * NPC_CLEARANCE", block)
        self.assertIn("nearest.Z + flatDir.Z * NPC_CLEARANCE", block)
        root = (0, 0, 0)
        npc = (4, 0, 0)
        before = math.sqrt((2.0 - npc[0]) ** 2 + (0.2 - npc[2]) ** 2)
        out = model_npc_avoid(root, (2.0, -1.7, 0.2), [npc])
        after = math.sqrt((out[0] - npc[0]) ** 2 + (out[2] - npc[2]) ** 2)
        self.assertGreaterEqual(after, 4.5)
        self.assertGreater(after, before)

if __name__ == "__main__":
    unittest.main(verbosity=2)
