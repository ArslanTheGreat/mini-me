"""Pass 1 round 18: options and card field guards.

draw and page accept a missing opts, reject a non-table opts by using {}, and return nil for a
non-table girl. Rarity, name and zone name fall back to safe strings, so a bad field can never
crash the card or print a table address. Bond remains clamped 0..1 and rounded to a whole percent.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


class CardPass1Round18(unittest.TestCase):
    def test_draw_guards_options_and_fields(self) -> None:
        body = src()
        self.assertIn("function CardArt.draw(parent, g, opts)\n\topts = opts or {}\n\tif type(opts) ~= \"table\" then\n\t\topts = {}\n\tend",
                      body)
        self.assertIn("if type(g) ~= \"table\" then\n\t\treturn nil\n\tend", body)
        self.assertIn('local rarityKey = type(g.rarity) == "string" and g.rarity or "Rough"', body)
        self.assertIn("local rank = RANK[rarityKey] or RANK.Rough", body)
        self.assertIn("local word = string.upper(rarityKey)", body)
        self.assertIn('local displayName = type(g.name) == "string" and g.name or tostring(g.name or "")', body)
        self.assertIn('local zoneName = type(g.zoneName) == "string" and g.zoneName or ""', body)
        self.assertIn("getNameSize(displayName), Enum.Font.BuilderSansBold, PAPER, displayName)", body)
        self.assertIn('Color3.fromRGB(140, 130, 120), zoneName, true)', body)

    def test_bond_guard_still_clamps_and_rounds(self) -> None:
        body = src()
        self.assertIn("rawBond = math.max(0, math.min(1, rawBond))", body)
        self.assertIn("local bondPercent = math.floor(rawBond * 100 + 0.5)", body)
        self.assertIn("string.format(\"LV %d - BOND %d%%\", level, bondPercent)", body)

    def test_page_guards_options_and_non_table_girl(self) -> None:
        body = src()
        page = body[body.index("function CardArt.page(parent, g, opts)"):]
        self.assertIn("opts = opts or {}\n\tif type(opts) ~= \"table\" then\n\t\topts = {}\n\tend", page)
        self.assertIn("if type(g) ~= \"table\" then\n\t\treturn nil\n\tend", page)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
