"""Pass 46 round 01: a tapped collection card button sits above the card art and opens detail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_grid_card_tap_button_on_top(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        gstart = src.index("if girl.met and girl.id")
        start = src.index("local button = Instance.new(\"TextButton\")", gstart)
        self.assertLess(start, src.index("openDetail(girl)", start))
        block = src[start:src.index("-- ---------------------------------------------------------------- the reveal cinematic", start)]
        for token in ("button.Active = true", "button.AutoButtonColor = false", "button.ZIndex = 40", "button.Size = UDim2.fromScale(1, 1)"):
            self.assertIn(token, block, token)
        self.assertIn("openDetail(girl)", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
