"""Pass 2 round 8: the tap page shows level and bond as a rank-colour bond bar plus a readable line."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round08(unittest.TestCase):
    def test_page_bond_bar_and_line(self) -> None:
        body = src()
        page = body.split("function CardArt.page(parent, g, opts)", 1)[1]
        self.assertIn("local rawCount = tonumber(opts.count) or tonumber(g.level) or 0", page)
        self.assertIn("local rawBond = tonumber(opts.bond) or 0", page)
        self.assertIn("rawBond = math.max(0, math.min(1, rawBond))", page)
        self.assertIn("local bondPercent = math.floor(rawBond * 100 + 0.5)", page)
        self.assertIn('local bondTrack = frame(page, "Bond track", UDim2.fromScale(0.09, 0.86), UDim2.fromScale(0.82, 0.022), RARITY_BAR_INK)',
                      page)
        self.assertIn('local bondFill = frame(bondTrack, "Bond fill", UDim2.fromScale(0, 0), UDim2.fromScale(math.clamp(rawBond, 0, 1), 1), rank.colour)',
                      page)
        self.assertIn("bondFill.ZIndex = 3", page)
        self.assertIn('local bondLine = text(page, "Bond line", { x = 0.09, y = 0.883, w = 0.82, h = 0.051 }, Enum.Font.BuilderSansBold, PAPER,',
                      page)
        self.assertIn('string.format("LV %d - BOND %d%%", level, bondPercent))', page)
        self.assertIn("bondLine.TextXAlignment = Enum.TextXAlignment.Left", page)
        self.assertIn("bondLine.ZIndex = 5", page)
        self.assertIn("heritageLine = text(page, \"Heritage\", { x = 0.09, y = 0.94, w = 0.82, h = 0.05 }", page)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
