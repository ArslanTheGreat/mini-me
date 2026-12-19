"""Pass 44 round 04: faceSlackOk rejects missing or zero stats and needs two pixels of room."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import ART, MAP_ART, read, mirror
from card_pass43_pin import hero_stats
from card_audit_pass42_pin import rect


class T(unittest.TestCase):
    def test_face_slack_guard(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("function CardArt.faceSlackOk()", src)
        block = src[src.index("function CardArt.faceSlackOk()"):src.index("-- pass 5:")]
        for token in (
            "if not finiteRect(CardArt.DATA) or not finiteRect(CardArt.HERO_STATS) then\n\t\treturn false\n\tend",
            "if CardArt.HERO_STATS.w <= 0 or CardArt.HERO_STATS.h <= 0 then\n\t\treturn false\n\tend",
            "local slack = CardArt.DATA.h - (CardArt.HERO_STATS.y + CardArt.HERO_STATS.h)",
            "return slack >= 2",
        ):
            self.assertIn(token, block, token)
        _dx, _dy, _dw, dh = rect(src, "DATA")
        _x, y, _w, h = hero_stats(src)
        self.assertEqual(dh - (y + h), 2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
