"""Pass 44 round 05: detailMetrics sanitizes weird viewports through finiteViewport."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_finite_viewport_helper(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        self.assertIn("local function finiteViewport(viewW, viewH)", src)
        helper = src[src.index("local function finiteViewport(viewW, viewH)"):src.index("local function detailMetrics(viewW, viewH)")]
        for token in (
            "local w = tonumber(viewW) or 320",
            "local h = tonumber(viewH) or 480",
            "if w ~= w or w < 1 or w == math.huge or w == -math.huge then\n\t\tw = 320\n\tend",
            "if h ~= h or h < 1 or h == math.huge or h == -math.huge then\n\t\th = 480\n\tend",
            "return w, h",
        ):
            self.assertIn(token, helper, token)
        metrics = src[src.index("local function detailMetrics(viewW, viewH)"):src.index("local function clampDetailScroll")]
        self.assertIn("viewW, viewH = finiteViewport(viewW, viewH)", metrics)
        self.assertLess(metrics.index('if type(viewH) ~= "number"'), metrics.index("finiteViewport(viewW, viewH)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
