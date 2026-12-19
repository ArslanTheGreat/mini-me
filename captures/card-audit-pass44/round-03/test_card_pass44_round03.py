"""Pass 44 round 03: faceSplitOk uses finite rectangles and requires a zero gap."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import ART, MAP_ART, read, mirror


class T(unittest.TestCase):
    def test_finite_split_and_gap(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("local function finiteRect(r)", src)
        rect = src[src.index("local function finiteRect(r)"):src.index("-- pass 43: the face split")]
        self.assertIn('if type(r) ~= "table" then\n\t\treturn false\n\tend', rect)
        self.assertIn("return finiteNumber(r.x) and finiteNumber(r.y) and finiteNumber(r.w) and finiteNumber(r.h)", rect)
        split = src[src.index("function CardArt.faceSplitOk()"):src.index("function CardArt.faceRowsFit()")]
        self.assertIn("if not finiteRect(CardArt.HERO) or not finiteRect(CardArt.DATA) then\n\t\treturn false\n\tend", split)
        self.assertIn("and CardArt.DATA.y - (CardArt.HERO.y + CardArt.HERO.h) == 0", split)
        self.assertLess(split.index("finiteRect(CardArt.HERO)"), split.index("and CardArt.DATA.y -"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
