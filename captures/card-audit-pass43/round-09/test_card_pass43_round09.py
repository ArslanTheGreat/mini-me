"""Pass 43 round 09: narrow viewports show only the cards that fit without clipping."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_viewport_limit_helper_and_redraw(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function cardViewportLimit(): number", src)
        helper = src[src.index("local function cardViewportLimit(): number"):src.index("local function rebuildCards()")]
        for token in (
            "local camera = workspace.CurrentCamera",
            "if w ~= w or w < 1 or w == math.huge then",
            "if w < 700 then\n\t\treturn 1\n\tend",
            "if w < 1100 then\n\t\treturn 2\n\tend",
            "return MAX_CARDS",
        ):
            self.assertIn(token, helper, token)
        redraw = src[src.index("local function redraw()"):src.index("local function refresh()")]
        self.assertIn("for i, c in ipairs(cards) do", redraw)
        self.assertIn("if i > cardViewportLimit() then\n\t\t\tc.gui.Enabled = false\n\t\tend", redraw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
