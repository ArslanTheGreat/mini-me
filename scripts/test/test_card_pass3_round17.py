"""Pass 3 round 17: three-digit levels use a short stat line so they still fit the 76 px stat box."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round17(unittest.TestCase):
    def test_long_level_stat_fallback(self) -> None:
        body = src()
        block = body.split("local function statText(level: number, bondPercent: number): string", 1)[1].split("CardArt.statText = statText", 1)[0]
        self.assertIn('if level > 99 then\n\t\treturn string.format("L%d %d%%", level, bondPercent)\n\tend', block)
        self.assertIn('return string.format("LV %d - %d%%", level, bondPercent)', block)
        self.assertLess(block.index('if level > 99 then'), block.index('return string.format("LV %d - %d%%", level, bondPercent)'))
        self.assertIn('local full = string.format("LV %d - BOND %d%%", level, bondPercent)', block)
        self.assertIn("if ok and typeof(bounds) == \"Vector2\" and bounds.X <= CardArt.STAT.w then", block)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
