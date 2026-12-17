"""Pass 2 round 20: safe column gap guard plus a final polish guard over all pass 2 card changes."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round20(unittest.TestCase):
    def test_columns_gap_and_width_guards(self) -> None:
        body = src()
        self.assertIn("local g = tonumber(gap) or 6\n\tif g ~= g or g == math.huge or g == -math.huge or g < 0 then\n\t\tg = 6\n\tend",
                      body)
        self.assertIn("if not w or w ~= w or w < 1 then\n\t\treturn 2\n\tend", body)
        self.assertIn("if w == math.huge then\n\t\treturn 2\n\tend", body)
        self.assertIn("local fit = math.floor((w + g) / (CardArt.W + g))", body)
        self.assertLess(body.index("g = 6\n\tend"), body.index("local fit = math.floor((w + g) / (CardArt.W + g))"))

    def test_pass2_polish_present_and_neutral(self) -> None:
        body = src()
        for token in (
            "CardArt.TEXT_RULE", "CardArt.TITLE_HIGHLIGHT", "CardArt.FRAME_FOOT", "CardArt.ART_INSET",
            "CardArt.RANK_BADGE", "CardArt.SHINE_TIP", "CardArt.RARITY_EDGE", "CardArt.TOKEN_PLATE",
            "CardArt.ART_FLOOR", "statText", "Bond line", "Title bevel", "Rarity bevel", "Art depth",
            "Page title highlight", "Page stat strip edge", "Art floor",
        ):
            self.assertIn(token, body, "missing pass 2 polish: " + token)
        for banned in ("rainbow", "halo", "glow"):
            self.assertNotIn(banned, body.lower())
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(body.count('"Rarity shine"'), 1)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
