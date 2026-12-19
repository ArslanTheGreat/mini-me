"""Pass 50 round 05: card never sits inside the player head on small screens."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_head_clearance(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local HEAD_CLEARANCE = 13 / 5", src)
        block = between(src, "local function clearCompanionCFrame(rootPart, target)", "local function cardViewportLimit")
        for token in ("if dx * dx + dz * dz < HEAD_CLEARANCE * HEAD_CLEARANCE then", "local right = rootCf.RightVector", "candidate = CFrame.new(rootPos.X + (right.X / len) * HEAD_CLEARANCE, candidate.Position.Y, rootPos.Z + (right.Z / len) * HEAD_CLEARANCE)"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
