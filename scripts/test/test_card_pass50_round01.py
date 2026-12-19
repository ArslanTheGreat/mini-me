"""Pass 50 round 01: phone lead offset is the one the trail loop uses."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_phone_offset_used(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        helper = between(src, "local function companionSlotCFrame(rootPart, index)", "local function cardViewportLimit")
        self.assertIn("local camera = workspace.CurrentCamera", helper)
        self.assertIn("local viewW = camera and camera.ViewportSize and camera.ViewportSize.X or 1280", helper)
        self.assertIn("local target = cf * viewportOffset(index, viewW)", helper)
        self.assertIn("target = companionSlotCFrame(r, i) or target", src[src.index("RunService.RenderStepped:Connect(function(dt)"):])


if __name__ == "__main__":
    unittest.main(verbosity=2)
