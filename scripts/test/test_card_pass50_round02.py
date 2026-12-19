"""Pass 50 round 02: walls and props stop the floating card before it clips."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_wall_clearance(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function clearCompanionCFrame(rootPart, target)", src)
        block = between(src, "local function clearCompanionCFrame(rootPart, target)", "local function cardViewportLimit")
        for token in ("RaycastParams.new()", "Enum.RaycastFilterType.Exclude", "workspace:Raycast(origin, delta, params)", "if wallHit then", "CARD_W_SCALE * 0.5 - WORLD_MARGIN", "target = clearCompanionCFrame(r, target)"):
            self.assertIn(token, src if token == "target = clearCompanionCFrame(r, target)" else block, token)
        self.assertIn("target = clearCompanionCFrame(r, target)", src)
        loop = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        self.assertLess(loop.index("target = companionSlotCFrame(r, i) or target"), loop.index("target = clearCompanionCFrame(r, target)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
