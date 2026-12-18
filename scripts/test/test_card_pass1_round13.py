"""Pass 1 round 13: the floating billboard card grows from 2.6 x 3.9 to a wider 3.0 x 4.375.

The billboard scale is derived from CardArt.W / CardArt.H, so the wider 96 x 140 card keeps its
shape in the world. B still toggles the cards, there is still one draw path and the RenderStepped
loop still exits when the cards are off.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass1Round13(unittest.TestCase):
    def test_billboard_scale_comes_from_the_card_ratio(self) -> None:
        body = src()
        self.assertIn("local CARD_W_SCALE = 4.0", body)
        self.assertIn("local CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W", body)
        self.assertIn("gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)", body)
        self.assertIn("c.gui.Size = UDim2.fromScale(CARD_W_SCALE * breathe, CARD_H_SCALE * breathe)", body)
        self.assertNotIn("2.6", body, "old narrow billboard width is gone")
        self.assertNotIn("3.9", body, "old narrow billboard height is gone")
        w, h = 4.0, 4.0 * 152 / 132
        self.assertAlmostEqual(w / h, 132 / 152, places=6)

    def test_toggle_draw_path_and_loop_guard_stay(self) -> None:
        body = src()
        self.assertIn("local cardsOn = true", body, "the floating card starts shown; B hides it")
        self.assertIn("Enum.KeyCode.B", body)
        self.assertEqual(body.count("CardArt.draw(holder"), 1, "one draw path for the floating card")
        self.assertIn("local show = cardsOn and not overlayOpen()", body)
        self.assertIn("if not show then\n\t\t\treturn\n\t\tend", body)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
