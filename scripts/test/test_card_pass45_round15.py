"""Pass 45 round 15: detail card picture sits above the name and stat strip at 320 and 1920."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, detail_metrics


class T(unittest.TestCase):
    def test_detail_card_blocks_order(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        for token in ("CardArt.HERO = {", "CardArt.DATA = {", "CardArt.HERO_STATS = {"):
            self.assertIn(token, art)
        draw = art[art.index("function CardArt.draw("):art.index("-- ---------------------------------------------------------------- the tap page")]
        self.assertLess(draw.index('frame(data, "Data rule"'), draw.index('line(data, "Hero ability"'))
        self.assertLess(draw.index('line(data, "Hero ability"'), draw.index('line(data, "Hero stats"'))
        self.assertIn("detailCard.Position = UDim2.fromOffset", client)
        self.assertIn("detailPage.Position = UDim2.fromOffset(0, m.pageY)", client)
        for inner in (166.0, 392.0):
            m = detail_metrics(inner)
            self.assertGreater(m["page_h"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
