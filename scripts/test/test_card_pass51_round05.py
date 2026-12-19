"""Pass 51 round 05: every not-met card keeps its NOT MET tag and zone hint under the veil."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, read, mirror, draw_src


class T(unittest.TestCase):
    def test_veil_zone_hint_kept(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(src)
        self.assertIn('local coverVeil = frame(cover, "Redesign veil", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), Color3.fromRGB(12, 10, 14))', draw)
        self.assertIn("coverVeil.BackgroundTransparency = 0.35", draw)
        self.assertIn('line(coverVeil, "Redesign tag", 0, 24, CardArt.W, 18, CardArt.LINE_SIZE,', draw)
        self.assertIn('line(coverVeil, "Redesign where", 0, 42, CardArt.W, 18, CardArt.LINE_SIZE,', draw)
        self.assertIn("zoneName", draw[draw.index("local coverVeil"):])
        self.assertIn("heroStats.Text = CardArt.LOCKED_STATS", draw)
        self.assertLess(draw.index("heroStats.Text = CardArt.LOCKED_STATS"), draw.index('local coverVeil = frame(cover, "Redesign veil"'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
