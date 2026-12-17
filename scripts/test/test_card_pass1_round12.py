"""Pass 1 round 12: the tap page is a framed description page in the same card style.

Stone frame with 2 px rim and 1 px inner hairline, rank band down the left, solid title bar with
her name, cloth-tinted ability pill, framed description box with the whole ability sentence, stat
strip, and heritage only when she has one. Exactly one TextScaled = true remains, in text().
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


class CardPass1Round12(unittest.TestCase):
    def test_page_frame_band_and_title_bar(self) -> None:
        body = src()
        self.assertIn('local page = frame(parent, "Page", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), FRAME)', body)
        self.assertIn('rim.Name = "Page rim"', body)
        self.assertIn("rim.Thickness = CardArt.FRAME_W", body)
        self.assertIn('local inner = frame(page, "Page frame", UDim2.fromOffset(CardArt.FRAME_W, CardArt.FRAME_W),', body)
        self.assertIn("UDim2.new(1, -CardArt.FRAME_W * 2, 1, -CardArt.FRAME_W * 2), FRAME)", body)
        self.assertIn("innerLine.Color = FRAME_INK", body)
        self.assertIn('local band = frame(page, "Page band", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.025, 0.92), rank.colour)',
                      body)
        self.assertIn('local titleBar = frame(page, "Page title bar", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.88, 0.13), TITLE_BAR_INK)',
                      body)
        self.assertIn('local heading = text(page, "Name", { x = 0.09, y = 0.045, w = 0.82, h = 0.12 }, DISPLAY, PAGE_INK, g.name)',
                      body)

    def test_page_pill_description_box_and_stats(self) -> None:
        body = src()
        self.assertIn('local pill = frame(page, "Ability pill", UDim2.fromScale(0.07, 0.21), UDim2.fromScale(0.62, 0.09),', body)
        self.assertIn('local sentenceBox = frame(page, "Description box", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.88, 0.38), TEXT_BOX_INK)',
                      body)
        self.assertIn('sentenceEdge.Name = "Description box edge"', body)
        self.assertIn("sentenceEdge.Color = FRAME_RIM", body)
        self.assertIn("sentenceEdge.Thickness = 1", body)
        self.assertIn("sentence.TextWrapped = true", body)
        self.assertIn('local statStrip = frame(page, "Page stat strip", UDim2.fromScale(0.06, 0.76), UDim2.fromScale(0.88, 0.09), RARITY_BAR_INK)',
                      body)
        self.assertIn('string.format("%s gem   -   %s trade   -   %s", g.family or "", g.role or "", g.rarity or "")', body)
        self.assertIn("if g.heritage and g.heritage ~= \"\" then", body)
        self.assertIn("heritageLine.TextTransparency = 0.25", body)

    def test_exactly_one_text_scaled_and_nil_guard(self) -> None:
        body = src()
        self.assertEqual(body.count("TextScaled = true"), 1, "only the text() helper scales")
        self.assertIn("function CardArt.page(parent, g, opts)", body)
        self.assertIn("opts = opts or {}", body)
        self.assertIn("if not g then\n\t\treturn nil\n\tend", body)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
