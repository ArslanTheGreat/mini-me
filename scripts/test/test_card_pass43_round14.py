"""Pass 43 round 14: the B toggle keeps the same viewport limit as redraw and RenderStepped."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_b_toggle_viewport_limit(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        start = src.index("if input.KeyCode == Enum.KeyCode.B then")
        block = src[start:src.index("changedEvent.OnClientEvent:Connect")]
        self.assertIn("for i, c in ipairs(cards) do", block)
        self.assertIn("if i > cardViewportLimit() then\n\t\t\t\tc.gui.Enabled = false\n\t\t\tend", block)
        self.assertLess(block.index("c.gui.Enabled = show"), block.index("if i > cardViewportLimit() then"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
