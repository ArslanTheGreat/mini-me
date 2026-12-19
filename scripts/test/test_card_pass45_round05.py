"""Pass 45 round 05: face picture sits above the name and ability/stat block with real worst fields."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_face_order_and_worst_case(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.FACE_ORDER = {", src)
        self.assertIn("CardArt.faceOrderOk = faceOrderOk", src)
        self.assertIn("CardArt.faceWorstCaseOk = faceWorstCaseOk", src)
        order = src[src.index("CardArt.FACE_ORDER = {"):src.index("-- face order check")]
        for token in ('"picture"', '"name"', '"rarity"', '"ability"', '"stats"'):
            self.assertIn(token, order)
        for token in ("CardArt.HERO = {", "CardArt.HERO_NAME = {", "CardArt.HERO_RARITY = {", "CardArt.HERO_ABILITY = {", "CardArt.HERO_STATS = {"):
            self.assertIn(token, src)
        rows = roster_rows()
        longest = max(rows, key=lambda r: len(r["ability"]))
        self.assertGreaterEqual(len(longest["ability"]), 60)
        self.assertIn("faceRowsFit()", src[src.index("local function faceWorstCaseOk()"):src.index("CardArt.faceWorstCaseOk = faceWorstCaseOk")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
