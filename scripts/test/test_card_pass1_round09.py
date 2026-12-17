"""Pass 1 round 9: the stat strip reads LV n - BOND p%, with finite and range guards.

Replaces the old "LEVEL n" footer row. Level is at least 1 and floored; bond is the 0..1 fraction
the callers pass, clamped and rounded to a whole percent. NaN and infinity fall back to 0.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


class CardPass1Round09(unittest.TestCase):
    def test_old_level_row_is_gone(self) -> None:
        body = src()
        self.assertNotIn("CardArt.LEVEL", body)
        self.assertNotIn('"Level"', body)
        self.assertNotIn("LEVEL %d", body)

    def test_stat_label_uses_stat_rect_and_bond_format(self) -> None:
        body = src()
        self.assertIn('local statLabel = line(root, "Stats", CardArt.STAT.x, CardArt.STAT.y, CardArt.STAT.w, CardArt.STAT.h,',
                      body)
        self.assertIn('string.format("LV %d - BOND %d%%", level, bondPercent)', body)
        self.assertIn("CardArt.LINE_SIZE,\n\t\t\tEnum.Font.BuilderSansExtraBold, LINE_INK,", body,
                      "the old 12 px BuilderSansExtraBold guard still matches this row")
        self.assertIn("statLabel.ZIndex = 5", body)

    def test_level_and_bond_guards(self) -> None:
        body = src()
        self.assertIn("if rawCount ~= rawCount or rawCount == math.huge or rawCount == -math.huge then", body)
        self.assertIn("local level = math.max(1, math.floor(rawCount))", body)
        self.assertIn("if rawBond ~= rawBond or rawBond == math.huge or rawBond == -math.huge then", body)
        self.assertIn("rawBond = math.max(0, math.min(1, rawBond))", body)
        self.assertIn("local bondPercent = math.floor(rawBond * 100 + 0.5)", body)
        self.assertIsNone(re.search(r"^CardArt\.LEVEL\s*=", body, re.M))
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
