"""Pass 2 round 7: the stat line is measured and falls back to a short bond form instead of a cut-off."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round07(unittest.TestCase):
    def test_stat_text_measured_and_short_fallback(self) -> None:
        body = src()
        self.assertIn("local function statText(level: number, bondPercent: number): string", body)
        self.assertIn('local full = string.format("LV %d - BOND %d%%", level, bondPercent)', body)
        self.assertIn('TextService:GetTextSize(full, CardArt.LINE_SIZE, Enum.Font.BuilderSansExtraBold, Vector2.new(1000, 1000))',
                      body)
        self.assertIn("bounds.X <= CardArt.STAT.w", body)
        self.assertIn('return string.format("LV %d - %d%%", level, bondPercent)', body)
        self.assertIn("CardArt.statText = statText", body)
        self.assertIn("local playerStat = statText(level, bondPercent)", body)
        self.assertIn("local statLabel = line(root, \"Stats\", CardArt.STAT.x, CardArt.STAT.y, CardArt.STAT.w, CardArt.STAT.h,\n\t\tCardArt.LINE_SIZE,\n\t\t\tEnum.Font.BuilderSansExtraBold, LINE_INK, playerStat)",
                      body)

    def test_short_form_fits_one_digit_level_and_full_bond(self) -> None:
        for level in range(1, 10):
            for bond in range(0, 101):
                full = "LV %d - BOND %d%%" % (level, bond)
                short = "LV %d - %d%%" % (level, bond)
                self.assertLessEqual(len(short), 11, "short form stays compact: %s" % short)
                self.assertLess(len(short), len(full))
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
