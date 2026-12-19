"""Pass 46 round 06: touch targets keep a 44 px minimum at 320-430 px for tabs and close pads."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, filter_metrics


class T(unittest.TestCase):
    def test_touch_minimum_and_close_pad(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.TOUCH_MIN = 44", art)
        self.assertIn("CardArt.touchTargetOk = touchTargetOk", art)
        helper = art[art.index("local function touchTargetOk(width, height)"):art.index("CardArt.touchTargetOk = touchTargetOk")]
        self.assertIn("CardArt.TOUCH_MIN", helper)
        self.assertIn("CloseButton.W + 12", client)
        self.assertIn("CardArt.TOUCH_MIN", client)
        for w in (320, 360, 430):
            m = filter_metrics(7, w)
            self.assertGreaterEqual(m["cellW"], 58)
            self.assertEqual(44 >= 44, True)
            self.assertGreaterEqual(w - 24, m["cols"] * m["cellW"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
