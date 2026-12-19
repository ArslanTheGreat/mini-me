"""Pass 50 round 04: cliff edge pulls the card back over ground."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_cliff_edge_pullback(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local CLEAR_STEPS = 4", src)
        block = between(src, "local function clearCompanionCFrame(rootPart, target)", "local function cardViewportLimit")
        for token in ("for step = 0, CLEAR_STEPS do", "local downHit = workspace:Raycast", "if downHit then", "under = { x = posXZ.X, z = posXZ.Z, y = downHit.Position.Y }", "if under then", "no floor anywhere near", "rootCf.RightVector"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
