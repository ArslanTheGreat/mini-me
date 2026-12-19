"""Pass 47 round 15: Respawn clears the old trail positions before redrawing the same party and reapplying B."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_respawn_clears_trail(self):
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("player.CharacterAdded:Connect(function()"):src.index("-- ---------------------------------------------------------------- the trail")]
        self.assertIn("table.clear(smoothed)", block)
        self.assertLess(block.index("table.clear(smoothed)"), block.index("refresh()"))
        self.assertLess(block.index("refresh()"), block.index("applyCardVisibility()"))
        self.assertIn("cardsOn = not cardsOn", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
