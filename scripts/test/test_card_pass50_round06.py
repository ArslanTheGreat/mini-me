"""Pass 50 round 06: billboard faces the camera and the anchor stays upright."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_facing_and_upright(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        for token in ("gui.AlwaysOnTop = false", "gui.LightInfluence = 0", "gui.Adornee = part", "local function uprightCFrame(value)", "return CFrame.new(p.X, p.Y, p.Z)", "c.part.CFrame = uprightCFrame(now)"):
            self.assertIn(token, src, token)
        self.assertNotIn("c.part.CFrame = now\n", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
