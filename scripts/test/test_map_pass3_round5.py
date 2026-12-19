"""Pass 3 round 5: the bag CARDS page fits a 320 px phone and has a working way out."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CARDS = SRC / "client" / "GirlCardsClient.luau"
BAG = SRC / "client" / "BagClient.luau"


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


class MapPass3Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CARDS.read_text(encoding="utf-8")
        self.code = strip_comments(self.raw)
        self.layout = self.code[self.code.index("local function layoutFilters()"):
                                self.code.index("local boundCamera = nil")]

    def test_filters_fit_the_320_px_bag_cards_page(self) -> None:
        # Seven filters: ALL plus six families. The old 84 px single row overran 296 px.
        old_total = 7 * 84 + 6 * 6
        self.assertGreater(old_total, 296, "old filter row must be the real 320 px overrun")
        for phrase in ("local FILTER_MIN_W = 58", "UIGridLayout",
                       "filterLayout.SortOrder = Enum.SortOrder.LayoutOrder",
                       "b.TextTruncate = Enum.TextTruncate.AtEnd",
                       "local FILTER_H = 44"):
            self.assertIn(phrase, self.code, phrase)

        def fit(screen):
            margin = 12
            min_w, gap, h = 58, 6, 44
            width = max(min_w, screen - margin * 2)
            count = 7
            cols = max(1, min(count, (width + gap) // (min_w + gap)))
            cell = (width - gap * (cols - 1)) // cols
            rows = -(-count // cols)
            bar_h = rows * h + (rows - 1) * gap
            return cols, cell, rows, bar_h, width

        for screen in (320, 360, 480, 1280):
            cols, cell, rows, bar_h, width = fit(screen)
            self.assertGreaterEqual(cell, 44, f"{screen}: tap target below 44 px")
            self.assertLessEqual(cols * cell + (cols - 1) * 6, width,
                                 f"{screen}: filters overrun the bar")
        cols, cell, rows, bar_h, width = fit(320)
        self.assertEqual((4, 69, 2, 94), (cols, cell, rows, bar_h),
                         "at 320 px seven filters wrap to two rows of 69 px cells")
        self.assertIn("filterLayout.CellSize = UDim2.fromOffset(cellW, FILTER_H)", self.layout)
        self.assertIn("filterBar.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, barH)", self.layout)
        self.assertIn("b.Size = UDim2.fromOffset(cellW, FILTER_H)", self.layout)

    def test_cards_page_has_a_close_button_and_escape(self) -> None:
        self.assertIn('local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))',
                      self.code)
        self.assertIn("local pageClose = CloseButton.make(page)", self.code)
        # 0b30f7d8 round 16: CloseButton and Escape both close through closePage().
        self.assertIn("pageClose.Activated:Connect(function()\n\tclosePage()\nend)", self.code)
        self.assertIn("if input.KeyCode == Enum.KeyCode.Escape and page.Visible then\n\t\tclosePage()",
                      self.code)
        self.assertNotIn("Enum.KeyCode.C", self.code, "C still belongs to stance")
        self.assertNotIn("[C] to close", self.code, "the hint no longer names a dead key")
        self.assertIn('_G.HG_openCards = togglePage', self.code)
        bag = BAG.read_text(encoding="utf-8")
        self.assertIn("_G.HG_openCards", bag, "the bag CARDS slot still opens this page")
        # Header and count clear the shared close button at 320 px.
        w = 320
        close_left = w - (6 + 100)
        title_right = 12 + (w - (12 + 100 + 6 + 6))
        self.assertLessEqual(title_right + 6, close_left)
        hint_right = 12 + (w - (24 + 108))
        count_left = w - 12 - 100
        self.assertLessEqual(hint_right + 8, count_left)
        self.assertIn("pageTitle.Size = UDim2.new(1, -(HudLayout.MARGIN + CloseButton.W + CloseButton.INSET + 6), 0, 20)",
                      self.code)
        self.assertIn("pageHint.Size = UDim2.new(1, -(HudLayout.MARGIN * 2 + 108), 0, 16)", self.code)

    def test_filters_relayout_on_open_and_viewport_resize(self) -> None:
        self.assertIn("local scrollY = 52 + tierBarH + 4 + barH + 4", self.layout)
        self.assertIn("scroll.Position = UDim2.fromOffset(HudLayout.MARGIN, scrollY)", self.layout)
        # Card pass 5 round 20 (596a1c2f) moved camera rebind to bindCamera; card pass 8 round 6
        # (460578a8) made the grid scroll height a clamped offset instead of a scale.
        self.assertIn("local scrollH = math.max(80, screenH - scrollY - 60)", self.layout)
        self.assertIn("scroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, scrollH)", self.layout)
        toggle = self.code[self.code.index("local function togglePage(on)"):
                           self.code.index("local function togglePage(on)") + 220]
        self.assertIn("layoutFilters()", toggle)
        self.assertIn('camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutFilters)', self.code)
        self.assertIn("math.max(page.AbsoluteSize.X, (camera and camera.ViewportSize.X) or 320)", self.layout)
        # Scroll keeps the 60 px bottom band clear at 320 px wide and 480 px tall.
        scroll_y = 52 + 94 + 4
        scroll_h = max(80, 480 - scroll_y - 60)
        self.assertGreaterEqual(scroll_h, 150, "card grid still gets usable height at 320 x 480")
        self.assertEqual(60, 480 - (scroll_y + scroll_h), "the 60 px bottom band stays clear")


if __name__ == "__main__":
    unittest.main()
