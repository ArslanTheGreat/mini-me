"""Pass 44 round 11: the RenderStepped loop restores a card when the window crosses back over 1280."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_render_transition_restore(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        loop = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        for token in (
            "local slotLimit = cardViewportSlots()",
            "if i <= slotLimit and show and not c.gui.Enabled then\n\t\t\t\tc.gui.Enabled = true",
            "elseif i > slotLimit and c.gui.Enabled then\n\t\t\t\tc.gui.Enabled = false",
        ):
            self.assertIn(token, loop, token)
        self.assertLess(loop.index("if i > cardViewportLimit() then"), loop.index("local slotLimit = cardViewportSlots()"))
        self.assertLess(loop.index("local slotLimit = cardViewportSlots()"), loop.index("if not show then"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
