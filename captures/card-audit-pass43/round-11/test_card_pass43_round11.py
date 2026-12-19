"""Pass 43 round 11: the RenderStepped visibility loop applies the viewport card limit."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_render_loop_limit(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        loop = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        self.assertIn("local show = cardsOn and not overlayOpen()", loop)
        self.assertIn("for i, c in ipairs(cards) do", loop)
        self.assertIn("if i > cardViewportLimit() then\n\t\t\t\tc.gui.Enabled = false\n\t\t\tend", loop)
        self.assertLess(loop.index("if c.gui.Enabled ~= show then"), loop.index("if i > cardViewportLimit() then"))
        self.assertIn("local target = r.CFrame * offsetFor(i)", loop)


if __name__ == "__main__":
    unittest.main(verbosity=2)
