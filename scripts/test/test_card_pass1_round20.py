"""Pass 1 round 20: final guard and caller parity for the wider card.

draw and page refuse a bad parent, a non-table opts and a non-table girl. All callers use
CardArt's own 96 x 140 sizes and no old 72 x 130 / 2.6 x 3.9 / 150 x 225 numbers remain in the two
card clients. Every BETA file has a byte-identical map copy.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class CardPass1Round20(unittest.TestCase):
    def test_draw_and_page_refuse_bad_parent_and_inputs(self) -> None:
        body = read(BETA / "shared" / "CardArt.luau")
        draw = body[body.index("function CardArt.draw(parent, g, opts)"):body.index("function CardArt.page(parent, g, opts)")]
        page = body[body.index("function CardArt.page(parent, g, opts)"):]
        for name, block in (("draw", draw), ("page", page)):
            with self.subTest(fn=name):
                self.assertIn('if typeof(parent) ~= "Instance" then\n\t\treturn nil\n\tend', block)
                self.assertIn('if type(opts) ~= "table" then\n\t\topts = {}\n\tend', block)
                self.assertIn('if type(g) ~= "table" then\n\t\treturn nil\n\tend', block)

    def test_clients_only_use_cardart_sizes_and_old_numbers_are_gone(self) -> None:
        comp = read(BETA / "client" / "GirlCompanions.luau")
        cards = read(BETA / "client" / "GirlCardsClient.luau")
        self.assertIn("CARD_W_SCALE * CardArt.H / CardArt.W", comp)
        self.assertNotIn("2.6", comp)
        self.assertNotIn("3.9", comp)
        self.assertIn("CardArt.columns(gridW, HudLayout.CARD_GAP)", cards)
        self.assertIn("CardArt.W + 4", cards)
        self.assertIn("CardArt.H + 4", cards)
        self.assertIn("CINEMA_FULL_W * CardArt.H / CardArt.W", cards)
        self.assertIn("growWidth * CardArt.H / CardArt.W", cards)
        for old in ("HudLayout.CARD_W", "HudLayout.CARD_H", "HudLayout.cardColumns", "0, 150, 0, 225", "0, 260, 0, 390"):
            self.assertNotIn(old, cards, "old card number left in client: %s" % old)

    def test_final_constants_and_map_parity(self) -> None:
        body = read(BETA / "shared" / "CardArt.luau")
        self.assertIn("CardArt.W = 96\nCardArt.H = 140", body)
        self.assertEqual(body.count("CardArt.PICTURE = { x = 6, y = 40, w = 84, h = 50 }"), 1)
        for gone in ("CardArt.FOOTER", "CardArt.LEVEL"):
            self.assertNotIn(gone, body, "old card row is gone: %s" % gone)
        pairs = [
            (BETA / "shared" / "CardArt.luau", MAP / "Shared" / "CardArt.luau"),
            (BETA / "client" / "GirlCompanions.luau", MAP / "Client" / "GirlCompanions.luau"),
            (BETA / "client" / "GirlCardsClient.luau", MAP / "Client" / "GirlCardsClient.luau"),
            (BETA / "shared" / "HudLayout.luau", MAP / "Shared" / "HudLayout.luau"),
        ]
        for left, right in pairs:
            with self.subTest(file=left.name):
                self.assertEqual(read(left), read(right), "%s map copy must match BETA" % left.name)
        layout = read(BETA / "shared" / "HudLayout.luau")
        self.assertIn("HudLayout.CARD_W = 72", layout, "HudLayout stays read-only at 72")
        self.assertIn("HudLayout.CARD_H = 130", layout, "HudLayout stays read-only at 130")


if __name__ == "__main__":
    unittest.main(verbosity=2)
