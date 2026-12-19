"""Pass 43 round 04: the stats row leaves a bottom margin inside DATA."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import ART, MAP_ART, read, mirror, hero_stats
from card_audit_pass42_pin import rect


class T(unittest.TestCase):
    def test_hero_stats_and_bottom_slack(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("function CardArt.faceBottomSlack()", src)
        self.assertIn("local slack = (tonumber(CardArt.DATA.h) or 0) - bottom", src)
        self.assertIn("return math.max(0, slack)", src)
        _dx, _dy, _dw, dh = rect(src, "DATA")
        x, y, w, h = hero_stats(src)
        self.assertEqual((x, y, w, h), (10.0, 67.0, 108.0, 15.0))
        slack = dh - (y + h)
        self.assertGreaterEqual(slack, 2.0)
        self.assertLessEqual(x + w, 128.0)
        self.assertEqual(slack, 2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
