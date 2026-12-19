"""Pass 45 round 13: after respawn the companion B hide/show state is applied again."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_respawn_reapplies_b_state(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("player.CharacterAdded:Connect(function()"):src.index("-- ---------------------------------------------------------------- the trail")]
        self.assertIn("task.wait(0.6)", block)
        self.assertIn("refresh()", block)
        self.assertIn("applyCardVisibility()", block)
        self.assertLess(block.index("refresh()"), block.index("applyCardVisibility()"))
        self.assertIn("cardsOn = not cardsOn", src)
        self.assertIn("return cardsOn and not overlayOpen()", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
