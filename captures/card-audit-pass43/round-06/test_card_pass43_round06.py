"""Pass 43 round 06: detail scroll position goes through a NaN-safe clamp helper."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_detail_scroll_clamp_helper(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        self.assertIn("local function clampDetailScroll(value, maxScroll)", src)
        helper = src[src.index("local function clampDetailScroll(value, maxScroll)"):src.index("layoutDetail = function()")]
        for token in (
            "local y = tonumber(value) or 0",
            "if y ~= y or y == math.huge or y == -math.huge then",
            "local limit = tonumber(maxScroll) or 0",
            "if limit ~= limit or limit < 0 or limit == math.huge then",
            "return math.max(0, math.min(limit, y))",
        ):
            self.assertIn(token, helper, token)
        layout = src[src.index("layoutDetail = function()"):src.index("page:GetPropertyChangedSignal")]
        self.assertIn("scrollY = clampDetailScroll(scrollY, maxScroll)", layout)
        self.assertLess(layout.index("local scrollY = detailScroll.CanvasPosition.Y"),
                        layout.index("scrollY = clampDetailScroll(scrollY, maxScroll)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
