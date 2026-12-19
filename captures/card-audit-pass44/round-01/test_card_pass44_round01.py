"""Pass 44 round 01: faceRowsFit rejects NaN and infinite row values."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import ART, MAP_ART, read, mirror


class T(unittest.TestCase):
    def test_finite_face_rows(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("local function finiteNumber(value)", src)
        number = src[src.index("local function finiteNumber(value)"):src.index("local function finiteRect")]
        for token in (
            "local n = tonumber(value)",
            "return n ~= nil and n == n and n ~= math.huge and n ~= -math.huge",
        ):
            self.assertIn(token, number, token)
        rows = src[src.index("function CardArt.faceRowsFit()"):src.index("function CardArt.faceBottomSlack()")]
        self.assertIn(
            "if not finiteNumber(row.x) or not finiteNumber(row.y) or not finiteNumber(row.w) or not finiteNumber(row.h) then",
            rows,
        )
        self.assertLess(rows.index("if not x or not y or not w or not h then"), rows.index("finiteNumber(row.x)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
