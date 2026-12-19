"""Pass 43 round 03: the face split keeps the image top half and the text lower half."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import ART, MAP_ART, read, mirror
from card_audit_pass42_pin import rect


class T(unittest.TestCase):
    def test_face_split_helper(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("function CardArt.faceSplitOk()", src)
        for token in (
            "CardArt.HERO.x == CardArt.DATA.x",
            "CardArt.HERO.w == CardArt.DATA.w",
            "CardArt.DATA.y == CardArt.HERO.y + CardArt.HERO.h",
            "CardArt.HERO.h >= CardArt.DATA.h",
        ):
            self.assertIn(token, src)
        hero = rect(src, "HERO")
        data = rect(src, "DATA")
        self.assertEqual(hero, (2.0, 2.0, 128.0, 112.0))
        self.assertEqual(data, (2.0, 114.0, 128.0, 84.0))
        self.assertEqual(hero[1] + hero[3], data[1])
        self.assertEqual(hero[2], data[2])
        self.assertGreater(hero[3], data[3])
        self.assertEqual(hero[2] * hero[3] / (hero[2] * (hero[3] + data[3])), 112.0 / 196.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
