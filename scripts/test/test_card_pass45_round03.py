"""Pass 45 round 03: the widest real stat line (level 999, bond 100%) fits the face stat row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows, text_width


class T(unittest.TestCase):
    def test_face_stat_line_worst_case(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.faceStatLine = faceStatLine", src)
        helper = src[src.index("local function faceStatLine(level, bondPercent)"):src.index("CardArt.faceStatLine = faceStatLine")]
        self.assertIn("math.max(1, math.min(999", helper)
        self.assertIn("math.max(0, math.min(100", helper)
        self.assertIn('"L%d %d%%"', helper)
        draw = src[src.index("function CardArt.draw("):src.index("-- ---------------------------------------------------------------- the tap page")]
        self.assertIn("local faceStatText, faceStatSize = CardArt.faceStatLine(level, bondPercent)", draw)
        self.assertIn("heroStats.Text = faceStatText", draw)
        self.assertIn("heroStats.TextSize = faceStatSize", draw)
        worst = "L999 100%"
        self.assertLessEqual(text_width(worst, 10, True), 108.0)
        self.assertLessEqual(text_width("LV 9 - BOND 100%", 10, True), 132.0)
        levels = sorted({int(r["slot"]) for r in roster_rows() if r.get("slot")} | {9})
        self.assertTrue(all(1 <= lvl <= 999 for lvl in levels))


if __name__ == "__main__":
    unittest.main(verbosity=2)
