"""Pass 50 round 03: ground floor sets the lowest safe card centre."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_ground_clearance(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local CARD_HALF_H = CARD_H_SCALE * 0.5", src)
        self.assertIn("local WORLD_MARGIN = 0.35", src)
        block = between(src, "local function clearCompanionCFrame(rootPart, target)", "local function cardViewportLimit")
        for token in ("local rootDown = workspace:Raycast(rootPos + Vector3.new(0, 1, 0), Vector3.new(0, -8, 0), params)", "local minY = floorY + CARD_HALF_H + WORLD_MARGIN", "if candidate.Position.Y < minY then", "candidate = CFrame.new(candidate.Position.X, minY, candidate.Position.Z)"):
            self.assertIn(token, block, token)
        self.assertGreaterEqual(card_height(src) / 2.0, 3.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
